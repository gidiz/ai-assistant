from __future__ import annotations

from dataclasses import dataclass

from app.core.config import (
    get_ai_provider,
    get_openai_api_key,
    get_openai_base_url,
    get_openai_model,
    get_system_prompt,
)
from app.schemas.chat import ChatRequest
from app.services.fake_ai import generate_fake_ai_reply
from app.services.openai_chat import OpenAIError, create_chat_completion


@dataclass(frozen=True)
class ChatResult:
    reply: str
    provider: str
    model: str | None


def _to_openai_messages(payload: ChatRequest) -> list[dict[str, str]]:
    if payload.message is not None:
        return [{"role": "user", "content": payload.message.strip()}]

    # payload.messages exists (validated by Pydantic)
    return [{"role": m.role.value, "content": m.content} for m in (payload.messages or [])]


def _with_system_prompt(messages: list[dict[str, str]], system_prompt: str) -> list[dict[str, str]]:
    system_prompt = (system_prompt or "").strip()
    if not system_prompt:
        return messages

    if messages and messages[0].get("role") == "system":
        return messages

    return [{"role": "system", "content": system_prompt}] + messages


def generate_reply(payload: ChatRequest) -> ChatResult:
    """Generate an assistant reply.

    Provider is selected via AI_PROVIDER (default: "fake").
    """

    provider = get_ai_provider()

    if provider == "fake":
        if payload.message is not None:
            user_text = payload.message
        else:
            messages = payload.messages or []
            last_user = next((m for m in reversed(messages) if m.role.value == "user"), None)
            user_text = last_user.content if last_user else messages[-1].content

        return ChatResult(reply=generate_fake_ai_reply(user_text), provider="fake", model=None)

    if provider != "openai":
        raise RuntimeError(f"Unsupported AI_PROVIDER: {provider!r} (expected 'fake' or 'openai')")

    api_key = get_openai_api_key()
    if not api_key:
        raise RuntimeError("AI_PROVIDER is 'openai' but OPENAI_API_KEY is not set")

    base_url = get_openai_base_url()
    model = get_openai_model()
    messages = _with_system_prompt(_to_openai_messages(payload), get_system_prompt())

    try:
        reply, returned_model = create_chat_completion(
            api_key=api_key,
            base_url=base_url,
            model=model,
            messages=messages,
        )
    except OpenAIError as e:
        # Keep the error as a RuntimeError; router will translate to HTTP response.
        raise RuntimeError(str(e)) from e

    return ChatResult(reply=reply, provider="openai", model=returned_model or model)
