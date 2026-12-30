import os

import requests

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


def ask_model(question: str) -> str:
    reply = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": question, "stream": False},
        timeout=300,
    )
    reply.raise_for_status()
    return reply.json()["response"]
