"""
Vector Store for Personal Knowledge Assistant (RAG)

Features:
- Semantic + hybrid chunking
- Ollama nomic-embed-text embeddings
- FAISS cosine similarity search
- Duplicate chunk prevention
- Persistent index + metadata storage
"""

import faiss
import pickle
import os
import numpy as np
import ollama
import spacy
from scipy.spatial.distance import cosine

DIM = 768  # Dimension of the embeddings


#  RAG implementation for storage and retrival
class VectorStore:
    def __init__(self, index_path="data/faiss.index", meta_path="data/metadata.pkl"):

        # storing the index and embeddings
        self.index_path = index_path
        self.meta_path = meta_path

        # usage of FAISS vector DB
        self.index = faiss.IndexFlatIP(DIM)
        self.chunks = []

        # spacy for sentence splitting
        self.nlp = spacy.blank("en")
        self.nlp.add_pipe("sentencizer")

        if os.path.exists(self.index_path):
            self.index = faiss.read_index(self.index_path)

        if os.path.exists(self.meta_path):
            with open(self.meta_path, "rb") as f:
                self.chunks = pickle.load(f)

    # text embedding
    def embed(self, text):
        response = ollama.embeddings(model="nomic-embed-text", prompt=text)
        vec = np.array(response["embedding"], dtype="float32")
        faiss.normalize_L2(vec.reshape(1, -1))
        return vec

    def split_sentence(self, text):
        doc = self.nlp(text)
        return [s.text.strip() for s in doc.sents if s.text.strip()]

    # chunking text for storage and retrival
    # chunking strategy --> Semantic chunking
    def chunk_text(self, text, max_char=1200, overlap=2, percentile_threshold=90):

        sentences = self.split_sentence(text)

        if len(sentences) <= 1:
            return [text]

        embeddings = [self.embed(s) for s in sentences]

        # using cosine to group similar context sentences and topic shifts
        distances = [
            cosine(embeddings[i], embeddings[i + 1]) for i in range(len(sentences) - 1)
        ]

        # threshold to avoid irrelavant texts
        threshold = np.percentile(distances, percentile_threshold)

        chunks = []
        current_chunk = []
        current_size = 0

        for i, sentence in enumerate(sentences):
            current_chunk.append(sentence)
            current_size += len(sentence)

            # topic break for holding a limited number of chunks, if breaks create new chunks
            topic_break = i > 0 and distances[i - 1] > threshold
            size_limit = current_size >= max_char

            # condition to limited size
            if topic_break or size_limit:
                chunks.append(" ".join(current_chunk))

                # overlap for retrival continuity
                current_chunk = current_chunk[-overlap:]
                current_size = sum(len(s) for s in current_chunk)

        if current_chunk:
            chunks.append(" ".join(current_chunk))
        return chunks

    # function to chunk the texts
    def add_chunks(self, chunks):
        existing = set(self.chunks)
        new_chunks = [c for c in chunks if c not in existing]

        if not new_chunks:
            return

        embeddings = [self.embed(chunk) for chunk in new_chunks]
        embeddings = np.vstack(embeddings).astype("float32")
        self.index.add(embeddings)
        self.chunks.extend(new_chunks)
        self._save()

    def search(self, query, top_k=5):
        qv = self.embed(query).reshape(1, -1)
        distance, indices = self.index.search(qv, top_k)
        results = []
        for idx in indices[0]:
            if idx != -1 and idx < len(self.chunks):
                results.append(self.chunks[idx])

        return results

    def _save(self):
        faiss.write_index(self.index, self.index_path)

        with open(self.meta_path, "wb") as f:
            pickle.dump(self.chunks, f)
