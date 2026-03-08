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
