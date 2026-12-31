"""Una llamada a Claude para los workflows de IA.

Lee ANTHROPIC_API_KEY (secreto del repo) y CLAUDE_MODEL (variable del repo, opcional).
"""
import os

import anthropic

DEFAULT_MODEL = "claude-opus-5-6"


def ask(system: str, user: str, max_tokens: int = 4000, effort: str = "low") -> str:
    """Devuelve el texto de la respuesta. Falla si Claude rechaza el pedido."""
    model = os.environ.get("CLAUDE_MODEL") or DEFAULT_MODEL
    client = anthropic.Anthropic()
    request = {
        "model": model,
        "max_tokens": max_tokens,
        "system": system,
        "messages": [{"role": "user", "content": user}],
        # El razonamiento siempre está activo en los modelos actuales; effort controla cuánto.
        "output_config": {"effort": effort},
    }
    if model.startswith("claude-haiku"):
        # Haiku no tiene fallback del lado del servidor.
        response = client.messages.create(**request)
    else:
        # Si el modelo rechaza el pedido por política, la API lo reintenta en otro modelo.
        response = client.beta.messages.create(
            **request, betas=["server-side-fallback-2026-07-01"], fallbacks="default"
        )
    if response.stop_reason == "refusal":
        raise RuntimeError("Claude rechazó el pedido")
    return "".join(block.text for block in response.content if block.type == "text").strip()
