from datetime import datetime, timezone
from uuid import uuid4

from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generate_reply

router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest) -> ChatResponse:
    request_id = uuid4().hex
    created_at = datetime.now(timezone.utc)

    try:
        result = generate_reply(payload)
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e)) from e

    return ChatResponse(
        reply=result.reply,
        provider=result.provider,
        model=result.model,
        request_id=request_id,
        created_at=created_at,
    )
