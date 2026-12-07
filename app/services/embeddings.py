from langchain_openai import OpenAIEmbeddings

from app import config

_embeddings = OpenAIEmbeddings(model=config.EMBEDDING_MODEL, api_key=config.OPENAI_API_KEY)


def embed_texts(texts: list[str]) -> list[list[float]]:
    return _embeddings.embed_documents(texts)


def embed_text(text: str) -> list[float]:
    return _embeddings.embed_query(text)
