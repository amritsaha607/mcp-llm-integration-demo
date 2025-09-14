from fastmcp import Client

from client.orchestrator import Orchestrator
from client.samples import *
from client.utils import (API_KEY_LOCATION, BASE_URL, DEFAULT_MODEL_NAME,
                          LOCAL_BOOKS_MCP_SERVER_URL)
from utils.llm import LLM

API_KEY = open(API_KEY_LOCATION, 'r').read()
model = LLM(
    base_url=BASE_URL,
    system_prompt='You are a helpful LLM',
    api_key=API_KEY,
    read_only=True,
    default_model=DEFAULT_MODEL_NAME,
)


async def list_tools(client: Client):
    mcp_tools = await client.list_tools()
    print('Available tools: ', mcp_tools)


async def use_tool(client, tool_name: str, args: dict):
    authors = await client.call_tool("get_unique_authors", arguments={})
    print("Fetched authors:", authors.content)


async def mcp_client():
    client = Client(LOCAL_BOOKS_MCP_SERVER_URL)

    orchestrator = Orchestrator(model, client)

    async with client:
        # # List tools
        # await list_tools(client)

        # # Use a tool
        # await use_tool(client, "get_unique_authors", {})

        # Perform user action
        # await orchestrator.perform_user_requested_action(PROMPT_NO_TOOL_REQUIRED)
        await orchestrator.perform_user_requested_action(PROMPT_ONE_TOOL_REQUIRED)
