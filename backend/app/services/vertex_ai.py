from google import genai
from google.genai.types import HttpOptions

from app.core.config import settings


class VertexAIService:
    def __init__(self):
        self.client = genai.Client(
            vertexai=True,
            project=settings.google_cloud_project,
            location=settings.google_cloud_location,
            http_options=HttpOptions(api_version="v1"),
        )

    def generate_response(self, message: str) -> str:
        response = self.client.models.generate_content(
            model=settings.gemini_model,
            contents=message,
        )

        return response.text

    def generate_rag_response(
        self,
        question: str,
        context: str,
    ) -> str:
        prompt = f"""
You are an Enterprise Knowledge Assistant.

You MUST answer ONLY using the provided context.

Rules:
- Do NOT invent information.
- If the answer is not found in the context, reply exactly:
"I couldn't find that information in the uploaded documents."
- Do NOT use Markdown (** or ##).
- Use plain text only.
- Keep the response professional and easy to read.

Use the following format exactly:

Answer

<well structured answer>

Source Documents

- Document 1
- Document 2

Context:
{context}

Question:
{question}

Answer:
"""

        response = self.client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
        )

        return response.text
