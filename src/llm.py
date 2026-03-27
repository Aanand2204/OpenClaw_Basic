import ollama
from .config import OLLAMA_MODEL

def generate_market_insight(raw_data: str) -> str:
    """Uses Ollama to generate a clear, insightful summary of the day's market."""
    prompt = f"""
You are an expert financial analyst. I will provide you with today's market closing data, including major stocks, gold, silver, and oil.
Your task is to write a brief, engaging, and highly readable daily market update for a Telegram channel.
Do NOT just repeat the raw numbers verbatim (unless highlighting). Instead, synthesize what the data tells us. Did tech stocks rally? Is gold up due to uncertainty? Give a 3-4 sentence professional summary.
Make sure to also explicitly highlight the top performing stock based on the provided data.

Raw Data:
{raw_data}

Provide only the summary, formatted elegantly with some emojis suitable for Telegram.
"""
    try:
        response = ollama.chat(model=OLLAMA_MODEL, messages=[
            {
                'role': 'user',
                'content': prompt,
            },
        ])
        return response['message']['content'].strip()
    except Exception as e:
        return f"⚠️ Error generating AI insight: {e}"
