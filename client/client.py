from fastmcp import Client

from client.utils import LOCAL_BOOKS_MCP_SERVER_URL


async def mcp_client():
    client = Client(LOCAL_BOOKS_MCP_SERVER_URL)

    async with client:
        mcp_tools = await client.list_tools()
        print('Available tools: ', mcp_tools)

        # Use a tool
        authors = await client.call_tool("get_unique_authors", arguments={})
        print("Fetched authors:", authors.content)
