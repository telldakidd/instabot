from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.routers import auth, leads, clients, projects, tasks, documents, activity, public

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="AgencyForge API",
    description="AI Consultancy Operating System — manage leads, clients, projects, and generate documents with AI.",
    version="1.0.0",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://web:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router)
app.include_router(leads.router)
app.include_router(clients.router)
app.include_router(projects.router)
app.include_router(tasks.router)
app.include_router(documents.router)
app.include_router(activity.router)
app.include_router(public.router)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "agencyforge-api"}
