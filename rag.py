import json
import faiss
from sentence_transformers import SentenceTransformer
import config


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(str(config.INDEX_PATH))
        with open(config.CHUNKS_PATH, encoding="utf-8") as f:
            self.chunks = json.load(f)
        self.model = SentenceTransformer(config.EMBED_MODEL)

    def search(self, question):
        query = self.model.encode([question], normalize_embeddings=True).astype("float32")
        scores, ids = self.index.search(query, config.TOP_K)
        return [self.chunks[i] for score, i in zip(scores[0], ids[0])
                if i >= 0 and score >= config.MIN_SCORE]
