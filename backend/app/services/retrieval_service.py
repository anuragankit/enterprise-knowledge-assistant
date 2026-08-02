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
        print("\n" + "=" * 70)
        print(f"🔎 User Question: {query}")
        print("=" * 70)

        embedding = self.embedding_service.embed_query(query)

        results = self.vector_store.search(
            embedding=embedding,
            k=k,
            threshold=1000,
        )

        print("\n📚 Retrieved Chunks\n")

        for item in results:
            print(
                f"📄 {item['document']} | "
                f"Chunk: {item.get('chunk_id', 'N/A')} | "
                f"Score: {item['score']:.4f}"
            )

        print("=" * 70 + "\n")

        return results
