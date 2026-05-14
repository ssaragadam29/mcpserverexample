from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo")
@mcp.tool("add", description="Add two numbers")
def add(x: int, y: int) -> int:
    """function to add two numbers"""

    return x + y