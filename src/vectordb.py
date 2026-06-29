import faiss
import numpy as np
import pickle
import os

from src.embedding import create_embeddings


class VectorDB:

    def __init__(self):

        self.index = None
        self.text_chunks = []

    def build(self, chunks):

        texts = [chunk["text"] for chunk in chunks]

        embeddings = create_embeddings(texts)

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(
            embeddings.astype(np.float32)
        )

        self.text_chunks = chunks

    def save(self):

        os.makedirs(
            "vectorstore",
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            "vectorstore/index.faiss"
        )

        with open(
            "vectorstore/chunks.pkl",
            "wb"
        ) as f:

            pickle.dump(
                self.text_chunks,
                f
            )

    def load(self):

        self.index = faiss.read_index(
            "vectorstore/index.faiss"
        )

        with open(
            "vectorstore/chunks.pkl",
            "rb"
        ) as f:

            self.text_chunks = pickle.load(f)