
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)


def generate_email(prompt, tone, email_type):

    full_prompt = f"""
    You are a professional email writing assistant.

    Email Type: {email_type}
    Email Tone: {tone}
    User Requirements: {prompt}

    Instructions:
    1. Write a professional and clear email.
    2. Include an appropriate subject line.
    3. Use the selected email tone.
    4. Correct grammar and spelling.
    5. Do not add fictional personal details.
    6. Return only the generated email.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=full_prompt
    )

    return response.text
