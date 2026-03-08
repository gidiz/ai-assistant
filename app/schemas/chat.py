from enum import Enum
from datetime import datetime

from pydantic import BaseModel, Field, model_validator


class ChatRole(str, Enum):
    system = "system"
    user = "user"
    assistant = "assistant"


class ChatMessage(BaseModel):
    role: ChatRole
    content: str = Field(..., min_length=1)


class ChatRequest(BaseModel):
    message: str | None = Field(
        default=None,
        min_length=1,
        description="Simple single-turn user message (beginner-friendly)",
    )
    messages: list[ChatMessage] | None = Field(
        default=None,
        description="Multi-turn chat history (production-style)",
    )

    @model_validator(mode="after")
    def _validate_payload(self):
        has_message = bool(self.message and self.message.strip())
        has_messages = bool(self.messages)

        if has_message == has_messages:
            raise ValueError("Provide exactly one of: 'message' or 'messages'")

        return self


class ChatResponse(BaseModel):
    reply: str = Field(..., description="Assistant reply")
    provider: str = Field(..., description="Which backend produced the reply (fake/openai)")
    model: str | None = Field(default=None, description="Model identifier when available")
    request_id: str = Field(..., description="Unique id for this request")
    created_at: datetime = Field(..., description="UTC timestamp for the response")
