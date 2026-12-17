from fastapi import FastAPI, HTTPException
from app.schemas import InquiryRequest, TriageResponse
from app.llm_service import analyze_inquiry_with_llm

app = FastAPI(
    title="JAIN University Inquiry Triage API",
    version="0.2.0",
    description="End-to-end FDE project: LLM + RAG + MCP + CI/CD + Azure"
)

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "jain-fde-inquiry-triage"}

@app.post("/triage", response_model=TriageResponse)
def triage_inquiry(payload: InquiryRequest):
    try:
        return analyze_inquiry_with_llm(payload.inquiry_id, payload.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM triage failed: {str(e)}")