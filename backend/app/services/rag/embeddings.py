from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
import os

MODEL_NAME = "all-MiniLM-L6-v2"  # compact, fast model
EMBEDDING_FILE = "data/embeddings/faiss_index.pkl"

class EmbeddingStore:
    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)
        self.index = None
        self.texts = []
        if os.path.exists(EMBEDDING_FILE):
            self.load_index()

    def embed_texts(self, texts):
        self.texts = texts
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)
        self.save_index()
        return embeddings

    def save_index(self):
        faiss.write_index(self.index, "data/embeddings/faiss_index.index")
        with open(EMBEDDING_FILE, "wb") as f:
            pickle.dump(self.texts, f)

    def load_index(self):
        self.index = faiss.read_index("data/embeddings/faiss_index.index")
        with open(EMBEDDING_FILE, "rb") as f:
            self.texts = pickle.load(f)

    def search(self, query, top_k=5):
        query_vec = self.model.encode([query])
        D, I = self.index.search(query_vec, top_k)
        results = [self.texts[i] for i in I[0]]
        return results
