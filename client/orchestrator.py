from agents import HostedMCPTool
from fastmcp.client import Client

from client.schema import GenericResponse, Tool
from client.utils import BASE_URL
from utils.llm import LLM


class Orchestrator:
    def __init__(self, llm: LLM, mcp: Client):
        self.llm = llm
        self.mcp = mcp

    async def get_required_tools(self, user_query: str) -> GenericResponse:
        available_tools = await self.mcp.list_tools()

        tool_check_prompt = f"""
        You are a model who responds to user query with a list of tools required from a list of provided toolset.
        Use the tools only if it's necessary. If no tool is required to perform the action, don't use any tool and simply respond to the query (in this case, return empty list of tools).
        The response must adhere to the provided schema. text_response is only for responding to user query, tools is for responding with a tools list.
        Available tools: {available_tools}

        User query: `{user_query}`
        """

        required_tools = self.llm.predict(
            tool_check_prompt, response_schema=GenericResponse)

        return required_tools

    async def get_response_using_tools(self, user_query: str, tools: list[Tool]):
        self.llm.predict(
            prompt=user_query,
            response_schema=GenericResponse,
        )

    async def perform_user_requested_action(self, user_query: str):
        tool_check_response = await self.get_required_tools(user_query)
        print(f"Tool check response: {tool_check_response}")

        required_tools = tool_check_response.required_tools

        response = await self.get_response_using_tools(user_query, tools=[HostedMCPTool(tool_config={
            "server_label": "localBookServer",
            "type": "mcp",
            # "allowed_tools": required_tools,
            "server_url": BASE_URL,
        })])

        print("response:", response)
