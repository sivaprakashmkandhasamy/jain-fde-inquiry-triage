from pydantic import BaseModel, Field
from typing import List, Optional

class InquiryRequest(BaseModel):
    inquiry_id: str = Field(..., example="INQ-2026-001")
    message: str = Field(..., example="Hi, I want MCA fees and hostel details for Jayanagar campus.")
    source: Optional[str] = Field(default="website", example="website")

class TriageResponse(BaseModel):
    inquiry_id: str
    program: str
    campus: Optional[str] = None
    intent: str
    urgency: str
    missing_info: List[str] = []
    suggested_reply: str
    route_to_crm: str
    sources_used: List[str] = []