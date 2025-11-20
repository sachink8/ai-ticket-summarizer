from fastapi import FastAPI
from pydantic import BaseModel
from .ai_service import mock_llm_response, TicketAnalysis

# This is the ASGI app uvicorn is looking for:
app = FastAPI(
    title="AI Ticket Summarizer",
    description="API that summarizes tickets, sets priority, and suggests next steps.",
    version="0.1.0",
)

class TicketRequest(BaseModel):
    ticket_text: str

class TicketResponse(BaseModel):
    summary: str
    priority: str
    suggested_next_steps: str

@app.post("/analyze", response_model=TicketResponse)
def analyze_ticket(payload: TicketRequest):
    analysis: TicketAnalysis = mock_llm_response(payload.ticket_text)
    return TicketResponse(
        summary=analysis.summary,
        priority=analysis.priority,
        suggested_next_steps=analysis.suggested_next_steps,
    )

@app.get("/")
def root():
    return {"status": "ok", "message": "AI Ticket Summarizer Running"}