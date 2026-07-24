from app.services.embedding_service import EmbeddingService

service = EmbeddingService()

embeddings = service.generate_embeddings(
    ["Hello World", "Artificial Intelligence is amazing."]
)

print(len(embeddings))
print(len(embeddings[0]))
