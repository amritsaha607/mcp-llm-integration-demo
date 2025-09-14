from fastmcp.client import Client

from client.schema import ToolsRequired
from utils.llm import LLM


class Orchestrator:
    def __init__(self, llm: LLM, mcp: Client):
        self.llm = llm
        self.mcp = mcp

    async def get_required_tools(self, user_query: str):
        available_tools = await self.mcp.list_tools()

        tool_check_prompt = f"""
        You are a model who responds to user query with a list of tools required from a list of provided toolset. 
        Use the tools only if it's necessary. If no tool is required to perform the action, don't use any tool (in this case, return empty list of tools).
        Available tools: {available_tools}

        User query: `{user_query}`
        """

        required_tools = self.llm.predict(
            tool_check_prompt, response_schema=ToolsRequired)

        return required_tools

    async def perform_user_requested_action(self, user_query: str):
        required_tools = await self.get_required_tools(user_query)
        print(f"required tools: {required_tools}")
