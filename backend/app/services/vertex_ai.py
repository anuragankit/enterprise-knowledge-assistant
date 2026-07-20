from vertexai import init
from vertexai.generative_models import GenerativeModel

from app.core.config import settings


class VertexAIService:
    def __init__(self):
        init(
            project=settings.google_cloud_project,
            location=settings.google_cloud_location,
        )

        self.model = GenerativeModel(settings.gemini_model)

    def generate_response(self, message: str) -> str:
        response = self.model.generate_content(message)
        return response.text