# AgencyForge — Build Plan

## Phase 1: Docs & Design ✅
- [x] architecture.md
- [x] build_plan.md
- [x] positioning.md
- [x] pricing.md
- [x] sales_playbook.md
- [x] delivery_sop.md
- [x] templates/ (proposal, SOW, contract, onboarding_form)
- [x] security_compliance.md

## Phase 2: Scaffold & Implement
- [x] Repo structure (apps/web, apps/api, infra/docker)
- [x] FastAPI app skeleton (main, config, DB)
- [x] SQLAlchemy models + Alembic migrations
- [x] Auth routes (register, login, me)
- [x] CRUD routes (leads, clients, projects, tasks, docs, activity)
- [x] LLM provider interface + Mock + Anthropic
- [x] Document generation endpoint
- [x] Public intake endpoint
- [x] Lead scoring logic
- [x] Lead → Client conversion
- [x] Next.js app skeleton
- [x] Login page
- [x] Dashboard page
- [x] Leads page (list + detail + intake)
- [x] Clients page
- [x] Projects page + task board
- [x] Document generator page
- [x] Public intake form page

## Phase 3: Infra & Tests
- [x] Dockerfile (API)
- [x] Dockerfile (Web)
- [x] docker-compose.yml
- [x] .env.example
- [x] API tests (auth, leads, provider)
- [x] Verify docker compose starts

## Phase 4: Documentation
- [x] README.md (quickstart + troubleshooting)
- [x] Seed data script

## Phase 5: Ship
- [x] Final commit + push
