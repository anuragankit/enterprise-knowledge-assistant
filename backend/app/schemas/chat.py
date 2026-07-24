from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., examples=["What technical skills does Ankit have?"])


class ChatResponse(BaseModel):
    answer: str
    sources: list[str]
    retrieved_chunks: int
