from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INDEX_PATH = BASE_DIR / "vector_store" / "index.faiss"
CHUNKS_PATH = BASE_DIR / "vector_store" / "chunks.json"

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 3
MIN_SCORE = 0.25  # lower this if valid questions are rejected
FALLBACK = "I couldn't find this in the shop's documents"
