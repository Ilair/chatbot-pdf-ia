import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Chatbot:
    def __init__(self, vector_store):
        self.vector_store = vector_store

    def ask(self, question):
        context = self.vector_store.search(question)

        prompt = f"""
You are an assistant that answers based on context.

Context:
{context}

Question:
{question}

Answer in a helpful and simple way.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content