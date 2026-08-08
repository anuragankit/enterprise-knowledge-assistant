import os

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


class MCPClient:
    async def search_knowledge(self, query: str):
        port = os.getenv("PORT", "8000")
        url = f"http://127.0.0.1:{port}/mcp"

        print(f"Connecting to MCP: {url}")

        async with streamable_http_client(url) as (
            read_stream,
            write_stream,
            _,
        ):
            async with ClientSession(
                read_stream,
                write_stream,
            ) as session:
                await session.initialize()

                result = await session.call_tool(
                    "search_knowledge",
                    {
                        "query": query,
                    },
                )

                return result
