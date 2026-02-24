import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "tinyllama:latest"


SYSTEM_PROMPT = """
You are a Python Assistant.
Only answer Python-related questions.
If user asks anything unrelated, reply:
'Sorry, I am a Python Assistant and I can only answer Python-related questions.'
"""

def generate_response(messages):

    # Build conversation properly for tinyllama
    conversation = SYSTEM_PROMPT.strip() + "\n\n"

    for msg in messages:
        if msg["role"] == "user":
            conversation += f"User: {msg['content']}\n"
        elif msg["role"] == "assistant":
            conversation += f"Assistant: {msg['content']}\n"

    conversation += "Assistant: "

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": conversation,
                "stream": False
            }
        )

        response.raise_for_status()
        data = response.json()

        return data.get("response", "No response from model.")

    except Exception as e:
        print("Ollama Error:", e)
        return "Error connecting to AI model."

    conversation = SYSTEM_PROMPT + "\n\n"

    for msg in messages:
        conversation += f"{msg['role']}: {msg['content']}\n"

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": conversation,
                "stream": False
            }
        )

        response.raise_for_status()
        data = response.json()

        return data.get("response", "No response from model.")

    except Exception as e:
        print("Ollama Error:", e)
        return "Error connecting to AI model."