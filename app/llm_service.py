import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.schemas import TriageResponse
from app.rag_service import retrieve_context

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are an admissions inquiry triage assistant for JAIN University.
Use ONLY the provided Context Documents to answer fee, eligibility, or hostel questions.
If the context does not contain the answer, do not guess—tell the student a counselor will confirm.
Return structured JSON matching the required schema:
- program: Identify the program (e.g., MCA, BCA, B.Tech, B.Sc, MBA) or "General".
- campus: Identify the campus (e.g., Jayanagar, Whitefield, Kanakapura Road) or "Unspecified".
- intent: Short snake_case label (e.g., fee_and_hostel_inquiry).
- urgency: "high", "medium", or "low".
- missing_info: List details needed to follow up (e.g., ["applicant_name", "phone_or_email"]).
- suggested_reply: Polite, concise 2-3 sentence reply grounded in the Context Documents.
- route_to_crm: Choose "LeadSquared", "HubSpot", or "Extraa Edge".
- sources_used: List the exact filenames of the Context Documents you used.
"""

def analyze_inquiry_with_llm(inquiry_id: str, message: str) -> TriageResponse:
    matched_docs = retrieve_context(message, top_k=2)
    context_text = "\n\n".join(
        [f"[{d['source']}]\n{d['content']}" for d in matched_docs]
    ) or "No matching documents found."

    prompt = f"""
Inquiry ID: {inquiry_id}
Student Message: {message}

Context Documents:
{context_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=TriageResponse,
        ),
    )

    data = json.loads(response.text)
    data["inquiry_id"] = inquiry_id
    data["sources_used"] = [d["source"] for d in matched_docs]
    return TriageResponse(**data)