from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., examples=[""])


class ChatResponse(BaseModel):
    answer: str
    sources: list[str]
    retrieved_chunks: int
