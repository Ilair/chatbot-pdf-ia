import numpy as np
from embeddings import get_embedding

class VectorStore:
    def __init__(self):
        self.texts = []
        self.vectors = []

    def add(self, text):
        embedding = get_embedding(text)
        self.texts.append(text)
        self.vectors.append(embedding)

    def load_from_file(self, path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    self.add(line)

    def cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def search(self, query, top_k=3):
        query_embedding = get_embedding(query)

        scores = []
        for i, vector in enumerate(self.vectors):
            sim = self.cosine_similarity(query_embedding, vector)
            scores.append((sim, self.texts[i]))

        scores.sort(reverse=True)
        return [text for _, text in scores[:top_k]]