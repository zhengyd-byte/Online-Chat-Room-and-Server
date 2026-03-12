# ds_protocol.py

# Starter code for assignment 3 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provides functions and data structures to format
data that is send to the DSU server
"""

import json
from collections import namedtuple
from Profile import Post

DataTuple = namedtuple('DataTuple', ['type', 'message', 'token'])
DirectDataTuple = namedtuple('DirectDataTuple', ['type', 'message'])


def extract_json(json_msg: str) -> DataTuple:
    '''
    Call the json.loads function on a json string
    and convert it to a DataTuple object
    '''
    try:
        json_obj = json.loads(json_msg)
        status = json_obj['response']['type']
        message = json_obj['response']['message']
        token = json_obj['response']['token']

    except json.JSONDecodeError:
        print("Json cannot be decoded.")

    return DataTuple(type=status, message=message, token=token)


def extract_direct_response(json_msg: str) -> DirectDataTuple:
    """
    Call the json.loads function on a json string
    and convert it to a DirectDataTuple object
    Using for extract response on direct message
    """
    try:
        json_obj = json.loads(json_msg)
        status = json_obj['response']['type']
        message = json_obj['response']['message']

    except json.JSONDecodeError:
        print("Json cannot be decoded.")
    except KeyError:
        status = json_obj['response']['type']
        message = json_obj['response']['messages']
        return DirectDataTuple(type=status, message=message)

    return DirectDataTuple(type, message)


def join(username: str, password: str) -> str:
    """
    function to format message of join server
    """
    data = {"join": {"username": username, "password": password, "token": ""}}
    json_msg = json.dumps(data)
    return json_msg


def post(token: str, user_post: str) -> str:
    """
    function to format message of sending post
    """
    data = {"token": token, "post": Post(user_post)}
    json_msg = json.dumps(data)
    return json_msg


def bio(token: str, user_bio: str) -> str:
    """
    function to format message of changing bio
    """
    data = {"token": token, "bio": Post(user_bio)}
    json_msg = json.dumps(data)
    return json_msg


def direct_message(token: str, user_message: str, recipient: str) -> str:
    """
    function to format message of send direct message
    """
    message = Post(user_message)
    message["recipient"] = recipient
    data = {"token": token, "directmessage": {"entry": message["entry"],
                                              "recipient": recipient,
                                              "timestamp": message["timestamp"]
                                              }
            }
    json_msg = json.dumps(data)
    return json_msg


def new_message(token: str) -> str:
    """
    function to format message of request new message
    """
    data = {"token": token, "directmessage": "new"}
    json_msg = json.dumps(data)
    return json_msg


def all_message(token: str) -> str:
    """
    function to format message of request all messages
    """
    data = {"token": token, "directmessage": "all"}
    json_msg = json.dumps(data)
    return json_msg
