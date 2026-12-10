import os

# app.config refuses to import without keys; the tests never call OpenAI or Pinecone.
os.environ.setdefault("OPENAI_API_KEY", "test-placeholder")
os.environ.setdefault("PINECONE_API_KEY", "test-placeholder")
