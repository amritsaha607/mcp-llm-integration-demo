import os

from utils.constants import RESOURCES_DIR
from utils.utils import read_props

BOOKS_DATA_LOCATION = os.path.join(RESOURCES_DIR, 'books.json')

props = read_props()
