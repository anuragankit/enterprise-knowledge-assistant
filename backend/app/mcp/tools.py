from mcp.server.fastmcp import FastMCP

from app.services.retrieval_service import RetrievalService

retrieval_service = RetrievalService()


def register_tools(mcp: FastMCP):
    @mcp.tool()
    def search_knowledge(query: str) -> list:
        """
        Search uploaded documents using semantic search.
        Returns the retrieved chunks.
        """

        return retrieval_service.retrieve(query)
