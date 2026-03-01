# AgencyForge — AI Consultancy Operating System

A complete, production-ready system for running a solo AI consultancy like an agency. Manage the full client lifecycle: **Lead → Qualify → Propose → Onboard → Deliver → Report → Retain**.

## What's Included

### Business Assets (`/docs`)
- **Positioning & ICPs** — 3 ideal customer profiles, service offers, scope boundaries
- **Pricing** — 3-tier packages with setup fees, retainers, and add-ons
- **Sales Playbook** — Instagram DM scripts, cold email templates, discovery call agenda, objection handling
- **Delivery SOPs** — Onboarding, implementation, QA, and handoff checklists
- **Templates** — Proposal, SOW, contract, onboarding form
- **Security & Compliance** — Data handling, logging policy, finance/trading disclaimers

### Software: Agency OS (`/apps`)
- **Lead management** — capture, score, qualify, convert
- **Client & project tracking** — status, packages, retainers
- **Task board** — kanban-style (backlog → in progress → done)
- **AI document generation** — proposals, SOWs, contracts, recaps, status updates
- **Public intake form** — shareable lead capture page
- **Admin dashboard** — stats, recent activity

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | Next.js 14 (TypeScript) |
| Backend | FastAPI (Python) |
| Database | PostgreSQL 16 |
| Cache/Queue | Redis 7 |
| Auth | JWT + bcrypt |
| LLM | Anthropic Claude (with MockProvider fallback) |
| Infrastructure | Docker Compose |

## Quick Start

### 1. Clone and configure
```bash
cp .env.example .env
# Edit .env if you want to add your ANTHROPIC_API_KEY (optional — mock provider works without it)
```

### 2. Start everything
```bash
docker compose up --build
```

### 3. Access the app
- **Web app:** http://localhost:3000
- **API docs:** http://localhost:8000/docs
- **API health:** http://localhost:8000/api/health

### 4. Log in
Default credentials (from seed data):
- **Email:** `admin@agencyforge.dev`
- **Password:** `admin123`

## Key User Flows

### Lead → Client → Project
1. Go to **Leads** → click **+ New Lead** (or share the public intake form at `/intake`)
2. Click **Score** to compute qualification score
3. Click **Convert** to create a client and project

### Generate Documents
1. Go to **Documents** → click **Generate Document**
2. Select type (proposal, SOW, contract, recap, status update)
3. Optionally link to a lead or project for context
4. Review the generated markdown

### Task Board
1. Go to **Projects** → click a project
2. Add tasks, move them between columns (backlog → in progress → done)

## API Endpoints

Full OpenAPI documentation available at http://localhost:8000/docs

| Method | Path | Description |
|---|---|---|
| POST | `/api/auth/register` | Register |
| POST | `/api/auth/login` | Login → JWT |
| GET | `/api/auth/me` | Current user |
| GET/POST | `/api/leads` | List / create leads |
| POST | `/api/leads/{id}/score` | Score a lead |
| POST | `/api/leads/{id}/convert` | Convert lead → client + project |
| GET/PUT | `/api/clients/{id}` | Client CRUD |
| GET/POST | `/api/projects` | Project CRUD |
| GET/POST | `/api/projects/{id}/tasks` | Task CRUD |
| POST | `/api/documents/generate` | Generate doc via LLM |
| GET | `/api/documents` | List documents |
| POST | `/api/public/intake` | Public intake form (no auth) |

## Running Tests

```bash
cd apps/api
pip install -r requirements.txt
pytest tests/ -v
```

## Project Structure

```
/
├── apps/
│   ├── api/                 # FastAPI backend
│   │   ├── app/
│   │   │   ├── models/      # SQLAlchemy models
│   │   │   ├── routers/     # API route handlers
│   │   │   ├── schemas/     # Pydantic schemas
│   │   │   ├── services/    # Business logic
│   │   │   ├── providers/   # LLM provider interface
│   │   │   └── main.py      # FastAPI app
│   │   ├── alembic/         # DB migrations
│   │   ├── tests/           # API tests
│   │   └── seed.py          # Sample data
│   └── web/                 # Next.js frontend
│       └── src/
│           ├── app/         # Pages (App Router)
│           ├── components/  # Shared components
│           └── lib/         # API client
├── docs/                    # Business assets
│   ├── templates/           # Proposal, SOW, contract templates
│   ├── architecture.md
│   ├── positioning.md
│   ├── pricing.md
│   ├── sales_playbook.md
│   ├── delivery_sop.md
│   └── security_compliance.md
├── infra/docker/            # Dockerfiles
├── docker-compose.yml
└── .env.example
```

## LLM Provider Design

The app uses a provider interface so you can swap LLM providers:

- **AnthropicProvider** — used when `ANTHROPIC_API_KEY` is set
- **MockProvider** — deterministic placeholder text, used by default

To add a new provider, implement the `LLMProvider` interface in `apps/api/app/providers/`.

## Troubleshooting

**Port already in use:**
```bash
docker compose down && docker compose up --build
```

**Database connection errors:**
Wait for the health check — the API waits for Postgres to be ready before starting.

**Reset everything:**
```bash
docker compose down -v  # removes volumes too
docker compose up --build
```

## Next Upgrades (v2 Roadmap)

- PDF export for generated documents
- Email sending (SMTP) for proposals
- Stripe invoicing integration
- Telegram webhook notifications
- Multi-user roles (admin, member, viewer)
- Refresh tokens
- File uploads / attachments
- Client portal (read-only view for clients)
