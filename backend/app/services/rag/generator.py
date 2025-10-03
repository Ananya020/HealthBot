from transformers import pipeline

# Can use HF LLM or OpenAI API
generator = pipeline("text2text-generation", model="google/flan-t5-base")

def generate_answer(query: str, context: list):
    prompt = f"Answer the query based on the following context:\n{context}\nQuery: {query}"
    result = generator(prompt, max_length=200)
    return result[0]['generated_text']

from transformers import pipeline

generator_pipeline = pipeline("text-generation", model="google/flan-t5-small")

class Generator:
    def generate(self, query, context):
        prompt = f"Context: {context}\nQuestion: {query}\nAnswer:"
        result = generator_pipeline(prompt, max_length=200, do_sample=False)
        return result[0]["generated_text"]
