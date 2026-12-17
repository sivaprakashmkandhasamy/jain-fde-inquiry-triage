from fastapi import FastAPI
from app.schemas import InquiryRequest, TriageResponse

app = FastAPI(
    title="JAIN University Inquiry Triage API",
    version="0.1.0",
    description="End-to-end FDE project: LLM + RAG + MCP + CI/CD + Azure"
)

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "jain-fde-inquiry-triage"}

@app.post("/triage", response_model=TriageResponse)
def triage_inquiry(payload: InquiryRequest):
    # Temporary rule-based mock before we plug in the real LLM next
    msg = payload.message.lower()
    program = "MCA" if "mca" in msg else "General"
    campus = "Jayanagar" if "jayanagar" in msg else "Unspecified"

    return TriageResponse(
        inquiry_id=payload.inquiry_id,
        program=program,
        campus=campus,
        intent="fee_and_admission_inquiry",
        urgency="medium",
        missing_info=["applicant_name", "phone_or_email"],
        suggested_reply=f"Thank you for contacting JAIN University about {program}. An admissions counselor will follow up shortly.",
        route_to_crm="LeadSquared"
    )