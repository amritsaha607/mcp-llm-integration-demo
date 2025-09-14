import json

from fastmcp import FastMCP

from server.utils import BOOKS_DATA_LOCATION, props
from utils.llm import LLM

API_KEY_LOCATION = props['llm']['apiKey']
BASE_URL = props['llm']['baseUrl']

API_KEY = open(API_KEY_LOCATION, 'r').read()
model = LLM(
    base_url=BASE_URL,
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
