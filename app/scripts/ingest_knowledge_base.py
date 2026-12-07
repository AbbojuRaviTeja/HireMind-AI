"""One-time (idempotent) script to embed KB_DOCUMENTS and upsert them into Pinecone.

Run from ai-service/ with: venv/Scripts/python -m app.scripts.ingest_knowledge_base
Safe to re-run: upserts are keyed by document id, so re-running just overwrites vectors.
"""

from app.data.kb_documents import KB_DOCUMENTS
from app.services.embeddings import embed_texts
from app.services.vector_store import upsert_documents


def run():
    texts = [doc["text"] for doc in KB_DOCUMENTS]
    print(f"Embedding {len(texts)} knowledge base documents...")
    vectors = embed_texts(texts)

    payload = [
        {
            "id": doc["id"],
            "values": vector,
            "metadata": {"text": doc["text"], "category": doc["category"]},
        }
        for doc, vector in zip(KB_DOCUMENTS, vectors)
    ]

    print(f"Upserting {len(payload)} vectors into Pinecone...")
    upsert_documents(payload)
    print("Done.")


if __name__ == "__main__":
    run()
