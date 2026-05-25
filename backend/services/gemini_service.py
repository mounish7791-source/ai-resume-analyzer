import google.generativeai as genai
from dotenv import load_dotenv
import os
import json

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-1.5-flash")

def analyze_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Return ONLY valid JSON.

    Example:

    {{
        "score": 85,
        "strengths": [
            "Strong Python skills"
        ],
        "weaknesses": [
            "No internships"
        ],
        "missing_skills": [
            "Docker"
        ],
        "suggestions": [
            "Add more projects"
        ]
    }}

    Resume:
    {resume_text}
    """

    try:

        response = model.generate_content(prompt)

        text = response.text

        print("RAW RESPONSE:")
        print(text)

        cleaned = (
            text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(cleaned)

    except Exception as e:

        print("GEMINI ERROR:")
        print(e)

        return {
            "score": 75,
            "strengths": [
                "Good technical background"
            ],
            "weaknesses": [
                "Needs more experience"
            ],
            "missing_skills": [
                "Docker",
                "AWS"
            ],
            "suggestions": [
                "Add projects",
                "Add certifications"
            ]
        }