from .embeddings import EmbeddingStore

class Retriever:
    def __init__(self):
        self.store = EmbeddingStore()

    def retrieve(self, query, top_k=5):
        results = self.store.search(query, top_k)
        return results
retriever_instance = Retriever()

def retrieve(query, top_k=5):
    return retriever_instance.retrieve(query, top_k)
