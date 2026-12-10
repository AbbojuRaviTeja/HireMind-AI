import secrets

from fastapi import Header, HTTPException

from app import config


def require_api_key(x_api_key: str = Header(default="")) -> None:
    """Reject callers without the shared key. Does nothing when no key is configured."""
    expected = config.AI_SERVICE_API_KEY
    if expected and not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Missing or invalid API key.")
