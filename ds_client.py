# Starter code for assignment 3 in ICS 32 Programming
# with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041

import socket
from collections import namedtuple
import ds_protocol as protocol

Connection = namedtuple('Connection', ['socket', 'send', 'recv'])


def send(server: str, port: int, username: str,
         password: str, message: str, bio: str = None):
    '''
    The send function joins a ds server and sends a message, bio, or both

    :param server: The ip address for the ICS 32 DS server.
    :param port: The port where the ICS 32 DS server is accepting connections.
    :param username: The user name to be assigned to the message.
    :param password: The password associated with the username.
    :param message: The message to be sent to the server.
    :param bio: Optional, a bio for the user.
    '''
    try:
        client = start_client(server, port)
        if client is None:
            return False
        _conn = init(client)
        print(f"client connected to {server} on port {port}\n")

        join_msg = protocol.join(username, password)

        _write_command(_conn, join_msg)
        resp = _get_response(_conn)

        if resp.type == "ok":
            print(resp.message, "\n")
            token = resp.token
            if message is not None:
                if not message.isspace() and len(message) > 0:
                    post_msg = protocol.post(token, message)
                    _write_command(_conn, post_msg)
                else:
                    print("Message can't be empty\n")
            else:
                print("Message can't be empty\n")

            if bio is not None:
                if not bio.isspace() and len(bio) > 0:
                    bio_msg = protocol.bio(token, bio)
                    _write_command(_conn, bio_msg)
                else:
                    print("Bio can't be empty\n")
            disconnect(_conn)
            return True
        else:
            return False
    except Exception:
        return False


def start_client(server: str, port: int) -> socket.socket:
    '''
    start client and create socket object by given server and port
    '''
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((server, port))
        return client
    except Exception:
        return None


def init(client: socket) -> Connection:
    '''
    initialize socket connection by namedtuple Connection
    '''
    try:
        f_send = client.makefile('w')
        f_recv = client.makefile('r')
    except Exception:
        raise Exception("Invalid socket connection")
    return Connection(socket=client, send=f_send, recv=f_recv)


def disconnect(_conn: Connection) -> None:
    '''
    diconnect socket connection
    '''
    print("client disconnect from server")
    _conn.send.close()
    _conn.recv.close()


def _write_command(_conn: Connection, cmd: str) -> None:
    '''
    send message to server
    '''
    _conn.send.write(cmd + '\r\n')
    _conn.send.flush()


def _get_response(_conn: Connection) -> protocol.DataTuple:
    '''
    get response from server as json string and extract it
    '''
    resp = _conn.recv.readline()
    resp = protocol.extract_json(resp)
    return resp
