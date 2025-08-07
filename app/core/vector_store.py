import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Tuple

class VectorStore:
    def __init__(self, embedding_model_name: str = "all-MiniLM-L6-v2"):
        # Load embedding model (CPU)
        self.model = SentenceTransformer(embedding_model_name)
        self.dimension = self.model.get_sentence_embedding_dimension()
        
        # Initialize FAISS index (Flat = exact search)
        self.index = faiss.IndexFlatL2(self.dimension)
        
        # Store original texts aligned with FAISS indices
        self.texts = []

    def add_texts(self, texts: List[str]):
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        self.index.add(embeddings)
        self.texts.extend(texts)

    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        query_vec = self.model.encode([query], convert_to_numpy=True)
        distances, indices = self.index.search(query_vec, top_k)

        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx == -1:
                continue
            results.append((self.texts[idx], dist))
        return results

    def reset(self):
        self.index.reset()
        self.texts = []
