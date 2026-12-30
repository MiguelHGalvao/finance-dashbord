"""Regras de acesso: a demonstração nunca é um fallback do ambiente privado."""
from __future__ import annotations

import hashlib
import hmac

from config import cfg


def app_mode() -> str:
    mode = str(cfg("APP_MODE", "private")).strip().lower()
    if mode not in {"private", "demo"}:
        raise ValueError("APP_MODE deve ser private ou demo.")
    return mode


def configured_password() -> str | None:
    password = cfg("APP_PASSWORD")
    if not isinstance(password, str) or not 12 <= len(password) <= 256 or not password.strip():
        return None
    return password


def fingerprint(password: str) -> str:
    # Marcador interno de sessão; não é um hash para armazenamento de senhas.
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def session_authorized(state, password: str | None) -> bool:
    token = state.get("_auth_token")
    return bool(password and isinstance(token, str)
                and hmac.compare_digest(token, fingerprint(password)))


def verify_password(attempt: str, password: str | None) -> bool:
    return bool(password and isinstance(attempt, str)
                and hmac.compare_digest(attempt.encode("utf-8"), password.encode("utf-8")))


def require_private_storage() -> None:
    if app_mode() != "private":
        raise RuntimeError("Persistência privada indisponível na demonstração.")
    if not configured_password():
        raise RuntimeError("Configure APP_PASSWORD para acessar a persistência privada.")
