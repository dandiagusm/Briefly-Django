import openai

# Replace with your OpenAI API key
openai.api_key = "YOUR_OPENAI_API_KEY"

def get_summary(text: str, max_tokens: int = 300) -> str:
    """
    Takes article text and returns a summarized version using OpenAI GPT.
    """
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": f"Summarize this article:\n{text}"}],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content
