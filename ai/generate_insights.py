import json
from core.schemas import AIInsights
import google.generativeai as genai


def build_ai_prompt(profile: dict) -> str:
    return f"""
You are a senior data analyst.

Analyze the following dataset summary and return insights.

DATA SUMMARY:
{profile}

RULES:
- Respond in JSON ONLY
- Follow this exact schema:

{{
  "overview": "string",
  "key_patterns": ["string"],
  "risks": ["string"],
  "recommendations": ["string"]
}}

No markdown. No explanations. No extra text.
"""

def generate_insights(profile: dict) -> AIInsights:
    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        build_ai_prompt(profile),
        generation_config={
            "temperature": 0.3,
            "response_mime_type": "application/json"
        }
    )

    raw = response.text

    try:
        parsed = json.loads(raw)
        return AIInsights(**parsed)

    except Exception as e:
        raise RuntimeError(f"AI parse failed: {e}")
