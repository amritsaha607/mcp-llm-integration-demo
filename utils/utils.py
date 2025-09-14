import json

from utils.constants import PROPS_LOCATION


def read_props():
    with open(PROPS_LOCATION, 'r') as f:
        return json.load(f)
