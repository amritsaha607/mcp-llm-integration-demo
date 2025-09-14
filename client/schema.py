from pydantic import BaseModel


class Tool(BaseModel):
    name: str
    arguments: dict


class ToolsRequired(BaseModel):
    tools: list[Tool]
