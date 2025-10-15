from fastmcp import FastMCP

##FastMCP 2.0
mcp = FastMCP("research-prompt")


@mcp.prompt()
def get_research_topic(topic: str) -> str:
    """
    Generate a user message asking for a topic to research
    """
    return f"Research the topic: {topic}"


if __name__ == "__main__":
    mcp.run(transport="http", port=8070)
