import pickle
from pathlib import Path

import faiss
import numpy as np


class VectorStore:
    def __init__(self):
        base_dir = Path(__file__).resolve().parents[2]

        self.index_path = base_dir / "faiss_index" / "index.faiss"
        self.metadata_path = base_dir / "faiss_index" / "metadata.pkl"

        self.index_path.parent.mkdir(parents=True, exist_ok=True)

        self.index = None
        self.metadata = []

        self.load()

    def load(self):
        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))

        if self.metadata_path.exists():
            with open(self.metadata_path, "rb") as f:
                self.metadata = pickle.load(f)

    def add_embeddings(
        self,
        embeddings: list[list[float]],
        filename: str,
        chunks: list[str],
    ):
        vectors = np.array(embeddings).astype("float32")

        if self.index is None:
            dimension = vectors.shape[1]
            self.index = faiss.IndexFlatL2(dimension)

        self.index.add(vectors)

        for i, chunk in enumerate(chunks):
            self.metadata.append(
                {
                    "document": filename,
                    "chunk_id": i,
                    "text": chunk,
                }
            )

        self.save()

    def search(
        self,
        embedding: list[float],
        k: int = 5,
        threshold: float = 1.2,
    ):
        if self.index is None:
            return []

        query = np.array([embedding]).astype("float32")

        distances, indices = self.index.search(query, k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):
            print(f"Distance: {distance:.4f} | Index: {idx}")

            if idx == -1:
                continue

            # if distance > threshold:
            #     continue

            if idx < len(self.metadata):
                item = self.metadata[idx].copy()

                item["score"] = float(distance)

                results.append(item)

        return results

    def save(self):
        faiss.write_index(self.index, str(self.index_path))

        with open(self.metadata_path, "wb") as f:
            pickle.dump(self.metadata, f)
