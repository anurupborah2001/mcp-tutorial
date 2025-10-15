try:
    # load environment variables from .env file (requires `python-dotenv`)
    from dotenv import load_dotenv

    load_dotenv(override=True)
except ImportError:
    pass
import asyncio
import os

from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

llm = ChatOpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("GITHUB_TOKEN"),
    model_name="gpt-4o-mini",
    temperature=0,
)

stdio_server_parameters = StdioServerParameters(
    command="python", args=["servers/math_server.py"]
)


async def main():
    print("Hello from langchain-mcp-adapters-tutorial!")
    async with stdio_client(stdio_server_parameters) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("session initialized")
            #  tools =  await session.list_tools()
            tools = await load_mcp_tools(session)

            # Create Agent which will be act as host exaple: CUrsor, Claude Desktop
            agent = create_react_agent(llm, tools)

            ## Invoke the agent with user request
            result = await agent.ainvoke(
                {"messages": [HumanMessage(content="What is 23 + 2 * 54?")]}
            )
            print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
