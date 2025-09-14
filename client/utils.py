import os

from utils.utils import read_props

props = read_props()
client_props = props['client']

LOCAL_BOOKS_MCP_SERVER_URL = client_props['localBooksMcpUrl']
