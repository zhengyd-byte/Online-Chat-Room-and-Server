"""
This module provide functions and data structures to format
data that is sent back to client
"""

import json
from collections import namedtuple


JoinTuple = namedtuple("JoinTuple", ["username", "password", "token"])
DirectMessageTuple = namedtuple("DirectMessageTuple", ["token", "directmessage"])


def extract_builder(data_tuple: namedtuple):
    def arrange_data(json_obj: dict) -> tuple:
        if data_tuple.__name__ == "JoinTuple":
            return json_obj["join"]["username"], json_obj["join"]["password"], json_obj["join"]["token"]
        elif data_tuple.__name__ == "DirectMessageTuple":
            return json_obj["token"], json_obj["directmessage"]
        return None

    def extract_json(json_msg: str):
        try:
            json_obj = json.loads(json_msg)
            extracted_data = arrange_data(json_obj)
            if extracted_data is None:
                return None
            return data_tuple(*extracted_data)
        except json.JSONDecodeError:
            print("Json cannot be decoded.")
            return None
    return extract_json

extract_join = extract_builder(JoinTuple)
extract_directmessage = extract_builder(DirectMessageTuple)
