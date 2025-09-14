from utils.utils import read_props

props = read_props()
client_props = props['client']

LOCAL_BOOKS_MCP_SERVER_URL = client_props['localBooksMcpUrl']
DEFAULT_MODEL_NAME = client_props['defaultModel']

API_KEY_LOCATION = props['llm']['apiKey']
BASE_URL = props['llm']['baseUrl']
