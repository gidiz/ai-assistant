import os


def get_env(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    if value is None:
        return default

    value = value.strip()
    return value or default


def get_openai_api_key() -> str | None:
    return get_env("OPENAI_API_KEY")


def get_openai_model() -> str:
    return get_env("OPENAI_MODEL", "gpt-4o-mini") or "gpt-4o-mini"


def get_openai_base_url() -> str:
    return get_env("OPENAI_BASE_URL", "https://api.openai.com/v1") or "https://api.openai.com/v1"


def get_ai_provider() -> str:
    """Select which chat backend to use.

    Default is "fake" so you can build and test the API without secrets.
    """

    return (get_env("AI_PROVIDER", "fake") or "fake").lower()


def get_system_prompt() -> str:
    """System prompt for the assistant.

    This is kept centralized so you can evolve behavior without touching routing code.
    """

    return (
        get_env(
            "AI_SYSTEM_PROMPT",
            "You are a helpful assistant. Answer clearly and concisely.",
        )
        or ""
    ).strip()
