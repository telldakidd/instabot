"""Seed script — run inside the API container to populate sample data."""
import uuid
from datetime import datetime

from app.database import SessionLocal
from app.models import User, Lead, Client, Project, Task, ActivityLog
from app.services.auth import hash_password


def seed():
    db = SessionLocal()

    # Check if data already exists
    if db.query(User).first():
        print("Database already seeded. Skipping.")
        db.close()
        return

    # Create owner user (password: admin123)
    user = User(
        id=uuid.uuid4(),
        email="admin@agencyforge.dev",
        password_hash=hash_password("admin123"),
        name="Agency Owner",
        role="owner",
    )
    db.add(user)

    # Create sample leads
    leads = [
        Lead(
            id=uuid.uuid4(),
            name="Sarah Mitchell",
            email="sarah@brightsmiledental.com",
            company="BrightSmile Dental",
            source="instagram",
            status="qualified",
            score=78,
            notes="Very interested in AI receptionist. Currently losing leads after hours.",
            tags=["dental", "high-intent"],
            intake_answers={
                "business_type": "Dental practice",
                "current_tools": "Google Calendar, basic website form",
                "pain_points": "Missing after-hours calls, slow follow-up on web inquiries",
                "budget_range": "$2K-$5K setup",
                "timeline": "This month",
                "how_found_us": "Instagram DM",
            },
        ),
        Lead(
            id=uuid.uuid4(),
            name="Marcus Chen",
            email="marcus@urbanstyle.co",
            company="UrbanStyle Co",
            source="cold_email",
            status="new",
            score=0,
            notes="DTC brand, selling streetwear. High ticket volume.",
            tags=["ecommerce", "dtc"],
            intake_answers={
                "business_type": "E-commerce / DTC fashion",
                "current_tools": "Shopify, Zendesk",
                "pain_points": "Customer support overwhelming — 200+ tickets/day",
                "budget_range": "$5K-$15K",
                "timeline": "This quarter",
            },
        ),
        Lead(
            id=uuid.uuid4(),
            name="James Rivera",
            email="james@riveraprop.com",
            company="Rivera Prop Trading",
            source="referral",
            status="contacted",
            score=55,
            notes="Small prop fund. Wants position monitoring and risk alerts dashboard.",
            tags=["trading", "finance"],
            intake_answers={
                "business_type": "Proprietary trading firm",
                "current_tools": "Custom Python scripts, Excel",
                "pain_points": "Manual position tracking, no real-time alerts",
                "budget_range": "$10K-$20K",
                "timeline": "Next month",
            },
        ),
    ]
    db.add_all(leads)
    db.flush()

    # Create a sample client (from first lead)
    client = Client(
        id=uuid.uuid4(),
        lead_id=leads[0].id,
        name="Sarah Mitchell",
        email="sarah@brightsmiledental.com",
        company="BrightSmile Dental",
        package="growth",
        monthly_retainer=1500,
        status="active",
        onboarded_at=datetime.utcnow(),
    )
    db.add(client)
    db.flush()

    # Create a sample project
    project = Project(
        id=uuid.uuid4(),
        client_id=client.id,
        name="BrightSmile Dental — AI Receptionist",
        description="24/7 AI receptionist for appointment booking, FAQ handling, and lead follow-up.",
        status="in_progress",
        package="growth",
    )
    db.add(project)
    db.flush()

    # Create sample tasks
    task_data = [
        ("Set up development environment", "done", 0),
        ("Build AI receptionist agent logic", "done", 1),
        ("Integrate with Google Calendar API", "in_progress", 2),
        ("Build monitoring dashboard", "backlog", 3),
        ("Configure SMS notifications", "backlog", 4),
        ("End-to-end testing", "backlog", 5),
        ("Client review session", "backlog", 6),
        ("Production deployment", "backlog", 7),
    ]
    for title, status, order in task_data:
        db.add(Task(
            id=uuid.uuid4(),
            project_id=project.id,
            title=title,
            status=status,
            order=order,
        ))

    # Activity log entries
    db.add(ActivityLog(
        entity_type="lead",
        entity_id=leads[0].id,
        action="created",
        details="Lead created from Instagram DM",
    ))
    db.add(ActivityLog(
        entity_type="lead",
        entity_id=leads[0].id,
        action="converted",
        details="Converted to client — Growth package",
    ))
    db.add(ActivityLog(
        entity_type="project",
        entity_id=project.id,
        action="created",
        details="Project created: AI Receptionist",
    ))

    db.commit()
    db.close()
    print("Database seeded successfully!")


if __name__ == "__main__":
    seed()
