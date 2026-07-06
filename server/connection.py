"""
This module provides functions to handling socket connection
"""
import socket
from collections import namedtuple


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
        raise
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
