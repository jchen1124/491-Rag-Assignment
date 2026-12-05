import requests

LLM_MODEL = "qwen2.5:7b"
OLLAMA_URL = "http://localhost:11434/api/generate"
CONTEXT_SIZE = 4096


def generate_answer(prompt):
    payload = {
        "model": LLM_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0,
            "num_ctx": CONTEXT_SIZE,
            "num_predict": 600
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    return response.json()["response"]