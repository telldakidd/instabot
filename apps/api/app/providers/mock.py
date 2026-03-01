from app.providers.base import LLMProvider

MOCK_RESPONSES = {
    "proposal": """# Proposal: AI Automation Solution

## Executive Summary
We propose building a custom AI automation solution tailored to your business needs.
This system will streamline your operations, reduce manual work by an estimated 60-70%,
and provide 24/7 automated handling of routine tasks.

## Proposed Solution
- Custom AI agent for automated customer interaction
- Integration with your existing tools and workflows
- Dashboard for monitoring and management
- Comprehensive documentation and training

## Timeline
- Week 1: Discovery & Design
- Weeks 2-3: Build & Integration
- Week 4: Testing & Launch

## Investment
Based on the Growth package: $7,500 setup + $1,500/month retainer.

---
*This is a mock-generated proposal. Connect your Anthropic API key for real AI generation.*
""",
    "sow": """# Statement of Work

## Project Overview
Implementation of an AI-powered automation system for client operations.

## Scope
1. AI agent development and configuration
2. System integration (CRM, email, scheduling)
3. Testing and quality assurance
4. Deployment and go-live support
5. Documentation and training

## Deliverables
| # | Deliverable | Due |
|---|---|---|
| 1 | Architecture document | Week 1 |
| 2 | Core AI agent | Week 2 |
| 3 | Integrations | Week 3 |
| 4 | Testing & launch | Week 4 |

## Timeline
4 weeks from kick-off to production deployment.

---
*This is a mock-generated SOW. Connect your Anthropic API key for real AI generation.*
""",
    "contract": """# Service Agreement

This Service Agreement is entered into between the Provider and Client.

## Terms
1. Provider will deliver services as described in the attached SOW.
2. Payment: 50% upfront, 50% on delivery.
3. Monthly retainer billed on the 1st, net 7.
4. Either party may terminate with 30 days written notice.
5. All custom work product transfers to Client upon full payment.

## Limitation of Liability
Provider liability is limited to fees paid in the prior 12 months.

**IMPORTANT:** This is a template only. Consult a licensed attorney before use.

---
*This is a mock-generated contract. Connect your Anthropic API key for real AI generation.*
""",
    "recap": """# Call Recap

## Key Discussion Points
- Client described current manual workflow taking ~20 hours/week
- Main pain points: slow response times, missed leads, no tracking
- Interested in Growth package with AI receptionist + CRM integration

## Next Steps
1. Send proposal by end of week
2. Client to gather API credentials for current tools
3. Schedule follow-up call for next Tuesday
4. Client to confirm budget approval with partner

---
*This is a mock-generated recap. Connect your Anthropic API key for real AI generation.*
""",
    "status_update": """# Weekly Status Update

## Progress This Week
- Completed AI agent core logic and initial testing
- Integrated with client's CRM (HubSpot) — syncing leads and contacts
- Built monitoring dashboard with key metrics

## Metrics
- AI agent response accuracy: 87% (target: 85%)
- Average response time: 1.2 seconds
- Tickets auto-resolved: 62%

## Next Week
- Email integration (SMTP + templates)
- Load testing
- Client review session (Thursday)

## Blockers
- None currently

---
*This is a mock-generated status update. Connect your Anthropic API key for real AI generation.*
""",
}


class MockProvider(LLMProvider):
    """Returns deterministic placeholder text. Used when no API key is configured."""

    async def generate_text(
        self,
        prompt: str,
        system: str = "",
        model: str = "",
        temperature: float = 0.7,
    ) -> str:
        prompt_lower = prompt.lower()
        for doc_type, response in MOCK_RESPONSES.items():
            if doc_type in prompt_lower:
                return response
        return (
            "# Generated Document\n\n"
            "This is a mock-generated document. To get real AI-powered generation, "
            "set your ANTHROPIC_API_KEY in the .env file.\n\n"
            f"**Prompt received:** {prompt[:200]}...\n"
        )
