from dataclasses import dataclass

@dataclass
class TicketAnalysis:
    summary: str
    priority: str
    suggested_next_steps: str

def mock_llm_response(ticket_text: str) -> TicketAnalysis:
    text_lower = ticket_text.lower()

    if "production" in text_lower or "outage" in text_lower:
        priority = "High"
    elif "login" in text_lower:
        priority = "High"
    elif "slow" in text_lower or "performance" in text_lower:
        priority = "Medium"
    else:
        priority = "Low"

    summary = ticket_text[:160] + ("..." if len(ticket_text) > 160 else "")

    if priority == "High":
        next_steps = "Escalate immediately and notify stakeholders."
    elif priority == "Medium":
        next_steps = "Investigate, reproduce, and plan fix for next sprint."
    else:
        next_steps = "Reply to user and add to backlog."

    return TicketAnalysis(summary, priority, next_steps)