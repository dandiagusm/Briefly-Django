import os
from dotenv import load_dotenv
import openai

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OpenAI API key not found. Please add it to the .env file.")

# Initialize OpenAI client
client = openai.OpenAI(api_key=api_key)

def get_summary(text: str, max_tokens: int = 300) -> str:
    """
    Summarize the input text using GPT-3.5-turbo.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # safe default model
            messages=[{"role": "user", "content": f"Summarize this article:\n{text}"}],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating summary: {str(e)}"
