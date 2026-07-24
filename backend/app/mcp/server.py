from mcp.server.fastmcp import FastMCP
from app.mcp.tools import register_tools

mcp = FastMCP(
    name="Enterprise Knowledge Assistant",
    stateless_http=True,
    json_response=True,
    streamable_http_path="/",
)

register_tools(mcp)
