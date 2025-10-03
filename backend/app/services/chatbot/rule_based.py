import yaml
import os

kb_file = os.path.join(os.path.dirname(__file__), "..", "..", "kb", "chatbot_faq.yaml")
with open(kb_file, "r") as f:
    kb = yaml.safe_load(f)

def get_bot_response(user_message: str) -> str:
    msg = user_message.lower()
    for key, responses in kb.get("responses", {}).items():
        if key in msg:
            return responses
    return "Sorry, I don't understand. Please ask another question."

from app.services.rag.retriever import retrieve
from app.services.rag.generator import generate_answer

def rag_response(user_message: str):
    context = retrieve(user_message)
    answer = generate_answer(user_message, context)
    return answer


from app.services.rag.embeddings import EmbeddingStore
from app.services.recommendations.kb_loader import load_all_kb_texts

kb_texts = load_all_kb_texts()  # flatten YAMLs into a list of strings
store = EmbeddingStore()
store.embed_texts(kb_texts)  # regenerates FAISS index
