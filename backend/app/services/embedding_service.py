from google.genai.types import EmbedContentConfig

from app.core.config import settings
from app.services.vertex_ai import VertexAIService


class EmbeddingService:
    def __init__(self):
        self.client = VertexAIService().client

    def embed_documents(self, chunks: list[str]) -> list[list[float]]:
        response = self.client.models.embed_content(
            model=settings.embedding_model,
            contents=chunks,
            config=EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=768,
            ),
        )

        return [embedding.values for embedding in response.embeddings]

    def embed_query(self, query: str) -> list[float]:
        response = self.client.models.embed_content(
            model=settings.embedding_model,
            contents=[query],
            config=EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=768,
            ),
        )

        return response.embeddings[0].values
