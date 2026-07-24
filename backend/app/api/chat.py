from fastapi import APIRouter
from app.mcp.client import MCPClient
from app.schemas.chat import ChatRequest, ChatResponse

from app.services.vertex_ai import VertexAIService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

vertex_ai = VertexAIService()
mcp_client = MCPClient()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    result = await mcp_client.search_knowledge(request.message)

    import json

    results = []

    for item in result.content:
        results.append(json.loads(item.text))
    if not results:
        return ChatResponse(
            response="I couldn't find relevant information in the uploaded documents."
        )

    context = "\n\n".join(
        [
            f"""
Document: {item["document"]}
Chunk: {item["chunk_id"]}

Content:
{item["text"]}
"""
            for item in results
        ]
    )

    response = vertex_ai.generate_rag_response(
        question=request.message,
        context=context,
    )

    sources = list(set(item["document"] for item in results))

    return ChatResponse(
        answer=response,
        sources=sources,
        retrieved_chunks=len(results),
    )
