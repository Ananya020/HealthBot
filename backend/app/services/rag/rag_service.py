from .retriever import Retriever
from .generator import Generator

class RAGService:
    def __init__(self):
        self.retriever = Retriever()
        self.generator = Generator()

    def answer(self, query, top_k=5):
        context_docs = self.retriever.retrieve(query, top_k)
        context_text = "\n".join(context_docs)
        answer = self.generator.generate(query, context_text)
        return answer
