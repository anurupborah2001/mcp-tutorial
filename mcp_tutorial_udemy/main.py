try:
    # load environment variables from .env file (requires `python-dotenv`)
    from dotenv import load_dotenv

    load_dotenv(override=True)
except ImportError:
    pass
import asyncio
import os
from langchain_openai import ChatOpenAI
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langgraph.prebuilt import create_react_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_core.messages import HumanMessage

llm = ChatOpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN"),
    model_name="gpt-4o-mini",
    temperature=0,
)

stdio_server_params = StdioServerParameters(
    command="python3",
    args=[
        "/Users/anuborah@sphnet.com.sg/IdeaProjects/mcp-tutorial-udemy/mcp_tutorial_udemy/servers/math_server.py"
    ],
)


async def main():
    async with stdio_client(stdio_server_params) as (reader, writer):
        async with ClientSession(read_stream=reader, write_stream=writer) as session:
            await session.initialize()
            print("session initialized")
            # tools =  await session.list_tools()
            # print(tools)
            llm_tools = await load_mcp_tools(session)
            agent = create_react_agent(llm, llm_tools)

            result = await agent.ainvoke(
                {"messages": [HumanMessage(content="What is 54 + 2 * 3?")]}
            )
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
