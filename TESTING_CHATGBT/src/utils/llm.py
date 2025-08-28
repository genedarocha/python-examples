import os
from typing import Optional

try:
    from openai import OpenAI
except Exception:  # pragma: no cover
    OpenAI = None  # type: ignore


def generate_response(system_prompt: str, user_prompt: str, model: Optional[str] = None) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    model_name = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    if not api_key or OpenAI is None:
        return (
            "[LLM disabled] Set OPENAI_API_KEY and install 'openai' to enable responses.\n"
            f"Model: {model_name}\nSystem: {system_prompt[:80]}...\nUser: {user_prompt[:120]}..."
        )

    client = OpenAI(api_key=api_key)

    try:
        resp = client.responses.create(
            model=model_name,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        content = getattr(resp, "output", None) or getattr(resp, "content", None)
        if isinstance(content, list) and content and hasattr(content[0], "text"):
            return content[0].text  # type: ignore
        if isinstance(content, str):
            return content
        return str(resp)
    except Exception:
        try:
            chat = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.3,
            )
            return chat.choices[0].message.content or ""
        except Exception as e:
            return f"[LLM error] {e}"
