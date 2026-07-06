"""
This module provides functions to handling socket connection
"""
import socket
from collections import namedtuple

class ServerError(Exception):
    """

    """

# Use namedtuple to pack multiple objects that are useful for
# communicate over the socket connection
Connection = namedtuple("Connection", ["socket", "send", "recv"])

def init(sock: socket) -> Connection:
    """
    init will then create file objects to handle input and output
    for a socket connection
    """
    try:
        f_send = sock.makefile("w")
        f_recv = sock.makefile("r")
    except:
        raise ServerError
    return Connection(
        socket = sock,
        send = f_send,
        recv = f_recv
    )

def disconnect(_conn: Connection):
    """
    close read and write file objects of a socket connection
    """
    _conn.send.close()
    _conn.recv.close()

def listen(_conn: Connection) -> str:
    """
    block until a new message has been received
    """
    return _read_command(_conn)

def _write_msg(_conn: Connection, msg: str):
    """
    send a message to client,
    appending a newline sequence and flushing the socket to
    send the message immediately
    """
    try:
        _conn.send.write(cmd + '\n')
        _conn.send.flush()
    except:
        raise ServerError


def _read_msg(_conn: Connection) -> str:
    """
    receive a message from client,
    remove the newline sequence before return
    """
    msg = _conn.recv.readline()[:-1]
    return msg
