# math_server.py
...

# weather_server.py

from mcp.server.fastmcp import FastMCP  # noqa: E402

mcp = FastMCP("Weather")


@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location."""
    print("This is a log from the SSE Server")
    return "It's always hot in New York"


if __name__ == "__main__":
    # mcp.run(transport="streamable-http")
    mcp.run(transport="sse")
