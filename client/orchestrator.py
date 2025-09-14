from fastmcp.client import Client

from utils.llm import LLM


class Orchestrator:
    def __init__(self, llm: LLM, mcp: Client):
        self.llm = llm
        self.mcp = mcp

    async def get_tool_check_prompt(self):
        pass

    async def perform_user_requested_action(self, user_query: str):
        available_tools = await self.mcp.list_tools()

        tool_check_prompt = f"""
        You are a model who responds to user query with a list of tools required from a list of provided toolset. Use the tools only if it's necessary. If no tool is required to perform the action, don't use any tool.
        Available tools: {available_tools}        

        User query: {user_query}
        """

        required_tools = self.llm.predict(tool_check_prompt)

        print(f"required tools: {required_tools}")
