from .embeddings import EmbeddingStore

class Retriever:
    def __init__(self):
        self.store = EmbeddingStore()

    def retrieve(self, query, top_k=5):
        results = self.store.search(query, top_k)
        return results
