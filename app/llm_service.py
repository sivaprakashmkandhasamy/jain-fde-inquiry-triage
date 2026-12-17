import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.schemas import TriageResponse

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are an admissions inquiry triage assistant for JAIN University.
Analyze the student's inquiry and extract structured data matching the required JSON schema.
- program: Identify the program (e.g., MCA, BCA, B.Tech, B.Sc, MBA) or "General" if unclear.
- campus: Identify the campus (e.g., Jayanagar, Whitefield, Kanakapura Road) or "Unspecified".
- intent: Short snake_case label (e.g., fee_inquiry, hostel_inquiry, eligibility_check, admission_deadline).
- urgency: "high", "medium", or "low".
- missing_info: List details needed to follow up (e.g., ["applicant_name", "phone_or_email", "ug_degree"]).
- suggested_reply: Polite, concise 2-sentence reply acknowledging the inquiry without inventing fee numbers or deadlines.
- route_to_crm: Choose "LeadSquared", "HubSpot", or "Extraa Edge" (default to "LeadSquared" for new admissions).
"""

def analyze_inquiry_with_llm(inquiry_id: str, message: str) -> TriageResponse:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Inquiry ID: {inquiry_id}\nStudent Message: {message}",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=TriageResponse,
        ),
    )

    data = json.loads(response.text)
    data["inquiry_id"] = inquiry_id  # Ensure ID always matches the request
    return TriageResponse(**data)