"""
This module provide functions and data structures to format
data that is sent back to client
"""

import json
from collections import namedtuple
from enum import Enum


class MsgType(Enum):
    JOIN = {"join": ""}
    DIRECTMESSAGE = {"token": "", "directmessage": ""}

    def __init__(self, msg_type: dict):
        self._type = msg_type

    def keys(self):
        return self._type.keys()


JoinTuple = namedtuple("JoinTuple", ["username", "password", "token"])
DirectMessageTuple = namedtuple("DirectMessageTuple", ["token", "directmessage"])

def extract_client_msg(rec_msg: str):
    rec_msg = extract_json(rec_msg)
    if rec_msg.keys() == MsgType.JOIN.keys():
        return extract_join(rec_msg)
    elif rec_msg.keys() == MsgType.DIRECTMESSAGE.keys():
        return extract_directmessage(rec_msg)
    return None

def extract_json(json_msg: str):
    try:
        json_obj = json.loads(json_msg)
        return json_obj
    except json.JSONDecodeError:
        print("Json cannot be decoded.")
        return None

def extract_builder(data_tuple: namedtuple):
    def arrange_data(json_obj: dict) -> tuple:
        if data_tuple.__name__ == "JoinTuple":
            return data_tuple(
                json_obj["join"]["username"],
                json_obj["join"]["password"],
                json_obj["join"]["token"]
            )
        elif data_tuple.__name__ == "DirectMessageTuple":
            return data_tuple(
                json_obj["token"],
                json_obj["directmessage"]
            )
        return None
    return arrange_data

extract_join = extract_builder(JoinTuple)
extract_directmessage = extract_builder(DirectMessageTuple)

def response(data: dict) -> str:
    json_msg = json.dumps(data)
    return json_msg

def join_response(token: str) -> str:
    data = {"response": {"type": "ok", "message": "", "token": token}}
    return response(data)

def error_response(msg: str) -> str:
    data = {"response": {"type": "error", "message": msg}}
    return response(data)

def message_request_response(msg: list):
    data = {"response": {"type": "ok", "messages": msg}}
    return response(data)

def message_sent_response():
    data = {"response": {"type": "ok", "message": "Direct message sent"}}
    return response(data)

def organize_directmsg(msg: str, sender: str, timestamp: str):
    data = {"message": msg, "from": sender, "timestamp": timestamp}
    return data

def organize_allmsg(all_self_msg: list, all_other_msg: list):
    data = {"self_msg": all_self_msg, "other_msg": all_other_msg}
    return data