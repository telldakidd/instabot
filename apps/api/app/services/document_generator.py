from app.providers.factory import get_provider

DOC_TYPE_PROMPTS = {
    "proposal": (
        "Generate a professional project proposal for an AI consultancy engagement.\n"
        "Client: {client_name} ({client_company})\n"
        "Package: {package}\n"
        "Pain points: {pain_points}\n"
        "Additional context: {context}\n\n"
        "Include: executive summary, proposed solution, deliverables, timeline, and investment."
    ),
    "sow": (
        "Generate a detailed Statement of Work for an AI implementation project.\n"
        "Client: {client_name} ({client_company})\n"
        "Project: {project_name}\n"
        "Package: {package}\n"
        "Description: {description}\n"
        "Additional context: {context}\n\n"
        "Include: scope, deliverables table, milestones, pricing, client responsibilities."
    ),
    "contract": (
        "Generate a plain-language service agreement for an AI consultancy engagement.\n"
        "Client: {client_name} ({client_company})\n"
        "Package: {package}\n"
        "Setup fee: {setup_fee}\n"
        "Monthly retainer: {monthly_retainer}\n"
        "Additional context: {context}\n\n"
        "Include: services, payment terms, IP, termination, liability. "
        "Add a note that the client should consult a licensed attorney."
    ),
    "recap": (
        "Generate a call recap document.\n"
        "Client/Lead: {client_name}\n"
        "Call notes: {notes}\n"
        "Additional context: {context}\n\n"
        "Include: key discussion points, decisions made, and next steps with owners."
    ),
    "status_update": (
        "Generate a weekly client status update.\n"
        "Client: {client_name} ({client_company})\n"
        "Project: {project_name}\n"
        "Current status: {status}\n"
        "Additional context: {context}\n\n"
        "Include: progress this week, metrics, next week plan, blockers."
    ),
}

SYSTEM_PROMPT = (
    "You are a professional AI consultancy document generator. "
    "Produce clear, well-structured markdown documents suitable for client delivery. "
    "Be specific and actionable. Use professional but approachable language."
)


async def generate_document(doc_type: str, variables: dict) -> str:
    """Generate a document using the configured LLM provider."""
    template = DOC_TYPE_PROMPTS.get(doc_type)
    if not template:
        raise ValueError(f"Unknown document type: {doc_type}")

    # Fill template with available variables, using empty string for missing ones
    safe_vars = {k: (v if v else "") for k, v in variables.items()}
    prompt = template.format_map(SafeDict(safe_vars))

    provider = get_provider()
    return await provider.generate_text(prompt=prompt, system=SYSTEM_PROMPT)


class SafeDict(dict):
    """Dict that returns empty string for missing keys in str.format_map()."""

    def __missing__(self, key):
        return ""
