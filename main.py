"""
This module is the main body to start the server
"""
import socket
import threading
from pathlib import Path
import server


def main():
    """
    get current IP address and start the server
    """
    hostname = socket.gethostname()
    IPAddr = socket.gethostbyname(hostname)
    start_server(IPAddr, 2021)

def message_exchange(rec_msg, _conn: Connection):
    """
    process the extracted rec_msg and send corresponding response
    back to client
    """
    if rec_msg is None:
        print("client disconnected")
        server.disconnect(_conn)

    elif type(rec_msg).__name__ == "JoinTuple":
        #use sql command to search for existing token
        statement = server.search_token(rec_msg.username, rec_msg.password)
        token = server.execute_sql_statement(_conn.db_conn, statement)[0][0]

        #if it's new user, generate a new token
        if token is None:
            token = server.generate_new_token()
            statement = server.add_new_user(rec_msg.username, rec_msg.password, token)
            server.execute_sql_statement(_conn.db_conn, statement)

        #send response back
        msg = server.join_response(token)
        server.write_msg(_conn, msg)

    elif type(rec_msg).__name__ == "DirectMessageTuple":
        statement = ""
        server.execute_sql_statement(_conn.db_conn, statement)


def listen_client(_conn: Connection, address) -> bool:
    """
    main loop body of server, listen client message and
    extract it from json string to dictionary, then use
    function message_exchange to handle the message and
    send response
    """
    print(f"client connected from {address[0]}")
    while True:
        rec_msg = server.connection.listen(_conn)
        # check and send response back to client
        if rec_msg == '':
            pass
        else:
            rec_msg = server.extract_client_msg(rec_msg)
            #process response, need a function to process response
            message_exchange(rec_msg, _conn)

def start_server(host_address, host_port):
    """
    body code of starting the server
    """
    db_conn = server.db_connect(Path(".") / "server/chat_database.db")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind((host_address, host_port))
        srv.listen()
        print(f"simple chat server listening on IP: {host_address} and port {host_port}")

        while True:
            try:
                connection, address = srv.accept()
                # pack connection to a namedtuple
                _conn = server.init(connection, db_conn)
                _conn.socket.settimeout(120)
                threading.Thread(target = listen_client, args = (_conn, address)).start()
            except TimeoutError:
                print("client disconnected")
                server.disconnect(_conn)
            except KeyboardInterrupt:
                print("Stopping server\n")
                server.disconnect(_conn)
                break

if __name__ == '__main__':
    main()




