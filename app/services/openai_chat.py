from __future__ import annotations

import json
import urllib.error
import urllib.request


class OpenAIError(RuntimeError):
    pass


def create_chat_completion(
    *,
    api_key: str,
    base_url: str,
    model: str,
    messages: list[dict[str, str]],
    timeout_s: float = 20.0,
) -> tuple[str, str | None]:
    """Call OpenAI Chat Completions API and return (reply_text, returned_model).

    This is intentionally minimal (stdlib only) for learning purposes.
    """

    url = base_url.rstrip("/") + "/chat/completions"

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
    }

    req = urllib.request.Request(
        url=url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise OpenAIError(f"OpenAI HTTP {e.code}: {body}") from e
    except urllib.error.URLError as e:
        raise OpenAIError(f"OpenAI connection error: {e}") from e

    data = json.loads(raw)

    try:
        reply = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        raise OpenAIError(f"Unexpected OpenAI response shape: {data}") from e

    returned_model = data.get("model")
    return (reply, returned_model)
