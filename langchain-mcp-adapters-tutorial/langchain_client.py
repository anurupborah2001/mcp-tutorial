try:
    # load environment variables from .env file (requires `python-dotenv`)
    from dotenv import load_dotenv

    load_dotenv(override=True)
except ImportError:
    pass
import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

llm = ChatOpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN"),
    model_name="gpt-4o-mini",
    temperature=0,
)

mcp_servers = {
    "math": {
        "command": "python",
        "args": [
            "/Users/anuborah@sphnet.com.sg/IdeaProjects/mcp-tutorial-udemy/langchain-mcp-adapters-tutorial/servers/math_server.py"
        ],
        "transport": "stdio",
    },
    "weather": {
        "url": "http://localhost:8000/sse",
        "transport": "sse",
    },
}


async def main():
    client = MultiServerMCPClient(mcp_servers)
    # open sessions and load tools
    # tools = []
    # for server_name in ["math", "weather"]:
    #     async with client.session(server_name) as session:
    #         server_tools = await load_mcp_tools(session)
    #         tools.extend(server_tools)

    ## OR
    tools = await client.get_tools()

    # create agent
    agent = create_react_agent(llm, tools)
    # run query
    # result = await agent.ainvoke({"messages": "What is 2 + 4?"})
    result = await agent.ainvoke({"messages": "What is the weather in San Francisco?"})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
