from config.settings import settings
from openai import OpenAI
import json

def analyze_resume_text(text: str) -> dict:
    if not settings.OPENAI_API_KEY:
        return {
            "score": 0,
            "feedback": "OpenAI API Key not configured.",
            "skills_detected": []
        }

    try:
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert technical recruiter analyzing resumes. Reply only in valid JSON with these keys: 'score' (number 0-10), 'feedback' (string), 'skills_detected' (list of strings)."},
                {"role": "user", "content": f"Analyze this resume:\n{text[:2000]}"}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {
            "error": str(e)
        }
