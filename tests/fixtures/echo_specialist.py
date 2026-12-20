"""A tiny stdio MCP server used by specialist-registry tests."""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("echo-specialist")


@mcp.tool()
def echo(text: str) -> dict:
    """Return the supplied text."""
    return {"text": text, "length": len(text)}


@mcp.tool()
def add(left: int, right: int) -> dict:
    """Add two integers."""
    return {"result": left + right}


if __name__ == "__main__":
    mcp.run(transport="stdio")
