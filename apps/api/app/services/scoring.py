from app.models.lead import Lead


def compute_lead_score(lead: Lead) -> int:
    """
    Rule-based lead qualification scoring (0-100).

    Factors:
    - Has company name: +10
    - Source quality: instagram/referral=+20, cold_email=+10, website=+15, other=+5
    - Intake completeness: +5 per answered field (max +30)
    - Budget mentioned in intake: +15
    - Timeline urgency in intake: +15
    """
    score = 0

    # Company provided
    if lead.company:
        score += 10

    # Source quality
    source_scores = {
        "referral": 20,
        "instagram": 20,
        "website": 15,
        "cold_email": 10,
    }
    score += source_scores.get(lead.source, 5)

    # Intake completeness
    answers = lead.intake_answers or {}
    filled = sum(1 for v in answers.values() if v and str(v).strip())
    score += min(filled * 5, 30)

    # Budget signal
    budget = str(answers.get("budget_range", "")).lower()
    if budget and budget not in ("", "none", "n/a", "not sure"):
        score += 15

    # Timeline urgency
    timeline = str(answers.get("timeline", "")).lower()
    if any(word in timeline for word in ["asap", "urgent", "this month", "immediately"]):
        score += 15
    elif any(word in timeline for word in ["this quarter", "soon", "next month"]):
        score += 10

    return min(score, 100)
