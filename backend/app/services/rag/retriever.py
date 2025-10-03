import numpy as np
from app.services.rag.embeddings import embedder, load_faiss_index

index, documents = load_faiss_index()

def retrieve(query: str, top_k=3):
    q_emb = embedder.encode([query])
    D, I = index.search(np.array(q_emb), top_k)
    results = [documents[i] for i in I[0]]
    return results
