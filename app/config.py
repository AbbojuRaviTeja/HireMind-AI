import os

from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY", "")
PINECONE_INDEX_NAME = os.environ.get("PINECONE_INDEX_NAME", "hiremind-resume-kb")

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSION = 1536
CHAT_MODEL = "gpt-4o-mini"

# Shared secret with the backend. When empty (local development) the endpoints are open.
AI_SERVICE_API_KEY = os.environ.get("AI_SERVICE_API_KEY", "")

if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is required (set it in ai-service/.env)")
if not PINECONE_API_KEY:
    raise RuntimeError("PINECONE_API_KEY is required (set it in ai-service/.env)")
