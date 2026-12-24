"""Ollama connection and chat-response functions."""
import ollama

MODEL_NAME = "qwen3:0.6b"
OLLAMA_HOST = "http://localhost:11434"


def check_ollama_connection():
    """Return (success, readable_message) for the local Ollama service."""
    try:
        client = ollama.Client(host=OLLAMA_HOST)
        client.list()
        return True, "Ollama is running and reachable."
    except Exception as exc:
        return False, (
            "Cannot reach Ollama. Open the Ollama application or run "
            f"`ollama serve` in a terminal. Details: {exc}"
        )


def generate_reply(history):
    """Send the full conversation history to the local Qwen model."""
    client = ollama.Client(host=OLLAMA_HOST)
    messages = [
        {"role": item["role"], "content": item["content"]}
        for item in history
        if item.get("role") in ("user", "assistant")
    ]
    response = client.chat(
        model=MODEL_NAME,
        messages=messages,
        stream=False,
        options={"temperature": 0.7, "num_ctx": 2048},
    )
    answer = response.message.content.strip()
    if not answer:
        raise RuntimeError("The model returned an empty response.")
    return answer
