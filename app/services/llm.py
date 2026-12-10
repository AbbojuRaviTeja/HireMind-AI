"""One place that calls the chat model and returns a validated Pydantic object."""

from typing import Type, TypeVar

from langchain_openai import ChatOpenAI
from pydantic import BaseModel

from app import config

T = TypeVar("T", bound=BaseModel)


class LlmError(Exception):
    pass


def generate_structured(system: str, user: str, schema: Type[T]) -> T:
    model = ChatOpenAI(model=config.CHAT_MODEL, temperature=0.2, api_key=config.OPENAI_API_KEY, timeout=45)
    try:
        return model.with_structured_output(schema).invoke([("system", system), ("human", user)])
    except Exception as exc:  # noqa: BLE001
        raise LlmError("AI is temporarily unavailable. Please try again shortly.") from exc
