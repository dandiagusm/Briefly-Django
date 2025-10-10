import os
import requests
from dotenv import load_dotenv

load_dotenv()  # load .env file
HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

def get_summary(text: str):
    API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
    payload = {"inputs": text}
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
        return data[0]['summary_text']
    except Exception as e:
        return f"Error generating summary: {str(e)}"
