# AgencyForge — Architecture

## Overview

AgencyForge is an "Agency OS" that lets a solo AI-consultancy operator manage the full client lifecycle: **Lead → Qualify → Propose → Onboard → Deliver → Report → Retain**.

```
┌─────────────────────────────────────────────────────────┐
│                      BROWSER                            │
│              Next.js Frontend (port 3000)               │
│  ┌──────────┬──────────┬───────────┬──────────────────┐ │
│  │ Dashboard│  Leads   │ Projects  │  Doc Generator   │ │
│  └──────────┴──────────┴───────────┴──────────────────┘ │
└──────────────────────┬──────────────────────────────────┘
                       │ REST / JSON
┌──────────────────────▼──────────────────────────────────┐
│                FastAPI Backend (port 8000)               │
│  ┌──────────┬──────────┬───────────┬──────────────────┐ │
│  │ Auth/JWT │  CRUD    │ Doc Gen   │  Webhooks/Notif  │ │
│  └──────────┴──────────┴───────────┴──────────────────┘ │
│                       │                                  │
│         ┌─────────────┼─────────────┐                   │
│         ▼             ▼             ▼                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐          │
│  │ Postgres │  │  Redis   │  │ LLM Provider │          │
│  │  (5432)  │  │  (6379)  │  │  (Claude API)│          │
│  └──────────┘  └──────────┘  └──────────────┘          │
│                       │                                  │
│                ┌──────▼──────┐                           │
│                │ Celery      │                           │
│                │ Worker      │                           │
│                └─────────────┘                           │
└─────────────────────────────────────────────────────────┘
```

## Data Model

### users
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| email | VARCHAR(255) | unique |
| password_hash | VARCHAR(255) | bcrypt |
| name | VARCHAR(255) | |
| role | VARCHAR(50) | 'owner' (v1) |
| created_at | TIMESTAMP | |

### leads
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| name | VARCHAR(255) | |
| email | VARCHAR(255) | |
| company | VARCHAR(255) | nullable |
| source | VARCHAR(100) | instagram, cold_email, referral, website, other |
| status | VARCHAR(50) | new, contacted, qualified, disqualified, converted |
| score | INTEGER | 0-100, computed |
| notes | TEXT | |
| tags | JSON | array of strings |
| intake_answers | JSON | form responses |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

### clients
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| lead_id | UUID | FK → leads |
| name | VARCHAR(255) | |
| email | VARCHAR(255) | |
| company | VARCHAR(255) | |
| package | VARCHAR(50) | starter, growth, enterprise |
| monthly_retainer | DECIMAL | |
| status | VARCHAR(50) | active, paused, churned |
| onboarded_at | TIMESTAMP | |
| created_at | TIMESTAMP | |

### projects
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| client_id | UUID | FK → clients |
| name | VARCHAR(255) | |
| description | TEXT | |
| status | VARCHAR(50) | backlog, in_progress, done, archived |
| package | VARCHAR(50) | |
| created_at | TIMESTAMP | |
| updated_at | TIMESTAMP | |

### tasks
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| project_id | UUID | FK → projects |
| title | VARCHAR(255) | |
| description | TEXT | |
| status | VARCHAR(50) | backlog, in_progress, done |
| order | INTEGER | sort order |
| created_at | TIMESTAMP | |

### documents
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| project_id | UUID | FK → projects, nullable |
| lead_id | UUID | FK → leads, nullable |
| doc_type | VARCHAR(50) | proposal, sow, contract, recap, status_update |
| title | VARCHAR(255) | |
| content | TEXT | markdown |
| created_at | TIMESTAMP | |

### activity_log
| Column | Type | Notes |
|---|---|---|
| id | UUID | PK |
| entity_type | VARCHAR(50) | lead, client, project |
| entity_id | UUID | |
| action | VARCHAR(100) | |
| details | TEXT | |
| created_at | TIMESTAMP | |

## API Routes

### Auth
- `POST /api/auth/register` — create account
- `POST /api/auth/login` — get JWT
- `GET  /api/auth/me` — current user

### Leads
- `GET    /api/leads` — list (filter by status, source)
- `POST   /api/leads` — create (also used by public intake form)
- `GET    /api/leads/{id}` — detail
- `PUT    /api/leads/{id}` — update
- `POST   /api/leads/{id}/score` — compute qualification score
- `POST   /api/leads/{id}/convert` — convert lead → client + project

### Clients
- `GET    /api/clients` — list
- `GET    /api/clients/{id}` — detail
- `PUT    /api/clients/{id}` — update

### Projects
- `GET    /api/projects` — list
- `POST   /api/projects` — create
- `GET    /api/projects/{id}` — detail
- `PUT    /api/projects/{id}` — update

### Tasks
- `GET    /api/projects/{id}/tasks` — list tasks
- `POST   /api/projects/{id}/tasks` — create
- `PUT    /api/tasks/{id}` — update (status, reorder)
- `DELETE /api/tasks/{id}` — remove

### Documents
- `POST   /api/documents/generate` — generate doc via LLM
- `GET    /api/documents` — list (filter by type, project, lead)
- `GET    /api/documents/{id}` — detail

### Activity
- `GET    /api/activity` — list (filter by entity)
- `POST   /api/activity` — log entry

### Public
- `POST   /api/public/intake` — public lead intake form (no auth)

## Key User Flows

### 1. Lead Capture → Qualification
1. Prospect fills out public intake form (`/intake`)
2. System creates lead record with `status=new`
3. Owner views lead in dashboard, clicks "Score"
4. System applies qualification rules → sets score
5. Owner reviews, updates status to `qualified` or `disqualified`

### 2. Lead → Client → Project
1. Owner clicks "Convert" on a qualified lead
2. System creates client + project records
3. Owner selects package (starter/growth/enterprise)
4. Onboarding checklist auto-generated as tasks

### 3. Document Generation
1. Owner selects lead or project, picks doc type (proposal/SOW/contract)
2. System builds prompt from lead data + package details + template
3. LLM generates markdown document
4. Owner reviews/edits, saves
5. (v2: email/PDF export)

### 4. Delivery Workflow
1. Project has task board (backlog / in-progress / done)
2. Owner creates/reorders tasks
3. Tracks completion, generates status update via LLM

## LLM Provider Interface

```python
class LLMProvider(ABC):
    @abstractmethod
    async def generate_text(
        self,
        prompt: str,
        system: str = "",
        model: str = "",
        temperature: float = 0.7,
    ) -> str: ...

class AnthropicProvider(LLMProvider): ...
class MockProvider(LLMProvider): ...  # deterministic placeholders
```

Default: `MockProvider` when `ANTHROPIC_API_KEY` is not set.
