import faiss
import numpy as np
import pickle


class VectorStore:

    def __init__(self, dimension=768):

        self.dimension = dimension

        self.index = faiss.IndexFlatL2(dimension)

        self.metadata = []

    # -------------------------
    # ADD EMBEDDINGS
    # -------------------------
    def add(self, embedding, data):

        embedding = np.array(
            [embedding]
        ).astype("float32")

        self.index.add(embedding)

        self.metadata.append(data)

    # -------------------------
    # SEARCH
    # -------------------------
    def search(self, embedding, top_k=3):

        embedding = np.array(
            [embedding]
        ).astype("float32")

        distances, indices = self.index.search(
            embedding,
            top_k
        )

        results = []

        for i, idx in enumerate(indices[0]):

            if idx < len(self.metadata):

                results.append({

                    "score": float(
                        distances[0][i]
                    ),

                    "data": self.metadata[idx]
                })

        return results
    # -------------------------
    # SAVE
    # -------------------------
    def save(self, path):

        faiss.write_index(
            self.index,
            f"{path}/index.faiss"
        )

        with open(f"{path}/metadata.pkl", "wb") as f:

            pickle.dump(
                self.metadata,
                f
            )

    # -------------------------
    # LOAD
    # -------------------------
    def load(self, path):

        self.index = faiss.read_index(
            f"{path}/index.faiss"
        )

        with open(f"{path}/metadata.pkl", "rb") as f:

            self.metadata = pickle.load(f)