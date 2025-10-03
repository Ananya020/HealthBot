from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle
import os

# Load model
MODEL_NAME = "all-MiniLM-L6-v2"  # Small embedding model
embedder = SentenceTransformer(MODEL_NAME)

FAISS_INDEX_PATH = os.path.join(os.path.dirname(__file__), "../../data/embeddings/faiss_index.pkl")
DOCS_PATH = os.path.join(os.path.dirname(__file__), "../../data/embeddings/docs.pkl")

def build_faiss_index(documents: list):
    embeddings = embedder.encode(documents)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))
    
    # Save
    with open(DOCS_PATH, "wb") as f:
        pickle.dump(documents, f)
    with open(FAISS_INDEX_PATH, "wb") as f:
        pickle.dump(index, f)
    
    return index

def load_faiss_index():
    with open(DOCS_PATH, "rb") as f:
        docs = pickle.load(f)
    with open(FAISS_INDEX_PATH, "rb") as f:
        index = pickle.load(f)
    return index, docs
