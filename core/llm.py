import os
from dotenv import load_dotenv
from groq import Groq
from openai import OpenAI

load_dotenv()

# Prefer Groq (free + fast). Fallback to OpenAI if needed.
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def get_llm_client():
    if GROQ_API_KEY:
        return "groq", Groq(api_key=GROQ_API_KEY)
    elif OPENAI_API_KEY:
        return "openai", OpenAI(api_key=OPENAI_API_KEY)
    else:
        raise ValueError("No API key found. Please set GROQ_API_KEY or OPENAI_API_KEY in .env")

def call_llm(prompt: str, system_prompt: str = "You are a helpful assistant.", temperature: float = 0.2) -> str:
    provider, client = get_llm_client()

    if provider == "groq":
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",          # ← Correct working model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=1024
        )
        return response.choices[0].message.content.strip()

    else:  # openai
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=1024
        )
        return response.choices[0].message.content.strip()