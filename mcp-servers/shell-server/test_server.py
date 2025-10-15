#!/usr/bin/env python3
"""
Test script for the Terminal MCP Server
"""

import asyncio
import sys
from mcp.client.stdio import stdio_client


async def test_terminal_server():
    """Test the terminal server functionality"""

    # Connect to the server
    async with stdio_client(["python", "server.py"]) as (read_stream, write_stream):
        # Initialize the client
        client = stdio_client(read_stream, write_stream)

        # List available tools
        print("Listing available tools...")
        tools = await client.list_tools()
        print(f"Available tools: {[tool.name for tool in tools.tools]}")

        # Test simple command
        print("\nTesting simple command (ls)...")
        result = await client.call_tool("terminal", {"command": "ls -la"})
        print("Result:")
        for content in result.content:
            if hasattr(content, "text"):
                print(content.text)

        # Test command with timeout
        print("\nTesting command with timeout (sleep 2)...")
        result = await client.call_tool(
            "terminal", {"command": "sleep 2", "timeout": 5}
        )
        print("Result:")
        for content in result.content:
            if hasattr(content, "text"):
                print(content.text)

        # Test error case
        print("\nTesting error case (invalid command)...")
        result = await client.call_tool("terminal", {"command": "nonexistent_command"})
        print("Result:")
        for content in result.content:
            if hasattr(content, "text"):
                print(content.text)


if __name__ == "__main__":
    try:
        asyncio.run(test_terminal_server())
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    except Exception as e:
        print(f"Test error: {e}")
        sys.exit(1)
