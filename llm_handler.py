import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def ask_ai(question, profile=None):
    try:
        if profile:
            style = profile.get("response_style", "")

            if style == "simple":
                prompt = f"Explain in very simple and short sentences: {question}"
            elif style == "detailed":
                prompt = f"Explain clearly in detail: {question}"
            else:
                prompt = question
        else:
            prompt = question

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:
        print("Gemini Error:", e)
        return "I am having trouble connecting to the AI service."
