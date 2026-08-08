from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class RetrievalService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def retrieve(
        self,
        query: str,
        k: int = 5,
    ) -> list[dict]:
        self.vector_store.load()

        print("\n" + "=" * 70)
        print(f"🔎 User Question: {query}")
        print("=" * 70)

        embedding = self.embedding_service.embed_query(query)

        results = self.vector_store.search(
            embedding=embedding,
            k=k,
            threshold=1000,
        )

        # Remove duplicate document/chunk combinations.
        # The first occurrence is kept because FAISS results
        # are already ordered by relevance.
        unique_results = []
        seen = set()

        for item in results:
            key = (
                item.get("document"),
                item.get("chunk_id"),
            )

            if key in seen:
                continue

            seen.add(key)
            unique_results.append(item)

        print("\n📚 Retrieved Chunks\n")

        for item in unique_results:
            print(
                f"📄 {item['document']} | "
                f"Chunk: {item.get('chunk_id', 'N/A')} | "
                f"Score: {item['score']:.4f}"
            )

        print("=" * 70 + "\n")

        return unique_results
