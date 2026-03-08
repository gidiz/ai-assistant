def generate_fake_ai_reply(message: str) -> str:
    """Return a deterministic placeholder reply.

    Later, you will replace this with a real LLM call.
    """

    cleaned = message.strip()
    return f"(fake-ai) You said: {cleaned}"
