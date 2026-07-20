from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.vertex_ai import VertexAIService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
)

vertex_ai = VertexAIService()


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    response = vertex_ai.generate_response(request.message)

    return ChatResponse(
        response=response
    )