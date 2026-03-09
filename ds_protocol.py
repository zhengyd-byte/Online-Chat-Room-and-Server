# ds_protocol.py

# Starter code for assignment 3 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041

import json
from collections import namedtuple
from Profile import Post

# Namedtuple to hold the values retrieved from json messages.
# TODO: update this named tuple to use DSP protocol keys
DataTuple = namedtuple('DataTuple', ['type', 'message', 'token'])


def extract_json(json_msg: str) -> DataTuple:
    '''
    Call the json.loads function on a json string
    and convert it to a DataTuple object
    '''
    try:
        json_obj = json.loads(json_msg)
        type = json_obj['response']['type']
        message = json_obj['response']['message']
        token = json_obj['response']['token']

    except json.JSONDecodeError:
        print("Json cannot be decoded.")

    return DataTuple(type, message, token)


def join(username: str, password: str) -> str:
    data = {"join": {"username": username, "password": password, "token": ""}}
    json_msg = json.dumps(data)
    return json_msg


def post(token: str, post: str) -> str:
    data = {"token": token, "post": Post(post)}
    json_msg = json.dumps(data)
    return json_msg


def bio(token: str, bio: str) -> str:
    data = {"token": token, "bio": Post(bio)}
    json_msg = json.dumps(data)
    return json_msg

#
def direct_message(token: str, direct_message: str, username: str) -> str:
    message = Post(direct_message)
    message["recipient"] = username
    data = {"token": token, "directmessage": message}
    json_msg = json.dumps(data)
    return json_msg


def new_message(token: str):
    data = {"token": token, "directmessage": "new"}
    json_msg = json.dumps(data)
    return json_msg


def all_message(token: str):
    data = {"token": token, "directmessage": "all"}
    json_msg = json.dumps(data)
    return json_msg
