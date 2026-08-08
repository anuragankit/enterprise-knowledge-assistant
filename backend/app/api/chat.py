from fastapi import APIRouter
from app.mcp.client import MCPClient
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.vertex_ai import VertexAIService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    print("STEP 1: Chat endpoint called")

    vertex_ai = VertexAIService()
    mcp_client = MCPClient()

    print("STEP 2: Searching MCP")
    result = await mcp_client.search_knowledge(request.message)

    import json

    results = []

    print("STEP 3: Parsing retrieved chunks")

    for item in result.content:
        results.append(json.loads(item.text))

    if not results:
        print("STEP 4: No results found")

        return ChatResponse(
            answer="I couldn't find relevant information in the uploaded documents.",
            sources=[],
            retrieved_chunks=0,
        )

    print("STEP 5: Building context")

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

    print("STEP 6: Calling Vertex AI")

    response = vertex_ai.generate_rag_response(
        question=request.message,
        context=context,
    )

    print("STEP 7: Vertex AI returned successfully")

    sources = list(set(item["document"] for item in results))

    print("STEP 8: Returning response")

    return ChatResponse(
        answer=response,
        sources=sources,
        retrieved_chunks=len(results),
    )
