from pinecone import Pinecone, ServerlessSpec

from app import config

_pc = Pinecone(api_key=config.PINECONE_API_KEY)
_index = None


def get_index():
    global _index
    if _index is not None:
        return _index

    if config.PINECONE_INDEX_NAME not in _pc.list_indexes().names():
        _pc.create_index(
            name=config.PINECONE_INDEX_NAME,
            dimension=config.EMBEDDING_DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )

    _index = _pc.Index(config.PINECONE_INDEX_NAME)
    return _index


def upsert_documents(vectors: list[dict]) -> None:
    get_index().upsert(vectors=vectors)


def query_similar(vector: list[float], top_k: int = 6, category: str | None = None) -> list[dict]:
    """Nearest knowledge-base entries; with `category`, only entries filed under that category."""
    kwargs = {"filter": {"category": {"$eq": category}}} if category else {}
    result = get_index().query(vector=vector, top_k=top_k, include_metadata=True, **kwargs)
    return [
        {"text": match["metadata"]["text"], "category": match["metadata"].get("category", ""), "score": match["score"]}
        for match in result.get("matches", [])
    ]
