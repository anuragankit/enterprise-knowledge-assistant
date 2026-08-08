import asyncio

from app.mcp.client import MCPClient


async def main():
    client = MCPClient()

    result = await client.search_knowledge("Tell me about Ankit")

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
