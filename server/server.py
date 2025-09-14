import json

from fastmcp import FastMCP

from utils.constants import BOOKS_DATA_LOCATION
from utils.llm import LLM

API_KEY = open('resources/api-key.txt', 'r').read()
model = LLM(
    base_url='https://openrouter.ai/api/v1',
    system_prompt='You are a helpful LLM',
    api_key=API_KEY,
    read_only=True,
)

mcp = FastMCP(
    name="test-mcp-server",
    version="0.0.1",
)


def load_books_data():
    with open(BOOKS_DATA_LOCATION, 'r') as f:
        return json.load(f)


books_data = load_books_data()


@mcp.tool()
async def get_unique_authors():
    authors = set([item['author'] for item in books_data])
    return {
        'authors': list(authors),
    }
