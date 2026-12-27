from openai import OpenAI
from config import OPENAI_API_KEY

def ask_ai(question):
    if not OPENAI_API_KEY:
        raise RuntimeError("Set OPENAI_API_KEY in your environment to generate an answer.")

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text
