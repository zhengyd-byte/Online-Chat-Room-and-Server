"""
This module is the main body to start the server
"""
import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import server

db_lock = threading.Lock()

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
        return

    elif type(rec_msg).__name__ == "JoinTuple":
        #use db_lock to avoid concurrent search or update of database in multithread
        with db_lock:
            # use sql command to search for existing token
            search_result = server.execute_sql_statement(
                _conn.db_conn, server.search_user(username = rec_msg.username)
            )
        if search_result:
            token, username, password = search_result[0][0], search_result[0][1], search_result[0][2]
        else:
            token, username, password = None, None, None
        if rec_msg.username == username and rec_msg.password != password:
            #check password
            response = server.error_response("invalid username or password")
            print("response:", response)
            server.write_msg(_conn, response)
        else:
            #if it's new user, generate a new token
            if token is None:
                token = server.generate_new_token()
                # use db_lock to avoid concurrent search or update of database in multithread
                with db_lock:
                    server.execute_sql_statement(
                        _conn.db_conn, server.add_new_user(rec_msg.username, rec_msg.password, token)
                    )
                    server.execute_sql_statement(
                        _conn.db_conn, server.add_message_space(token)
                    )
            #send response back
            response = server.join_response(token)
            print("response:", response)
            server.write_msg(_conn, response)

    elif type(rec_msg).__name__ == "DirectMessageTuple":
        if rec_msg.directmessage == "all":
            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                all_self_msg = server.get_handler(
                    _conn.db_conn,
                    server.get_all_self_msg(rec_msg.token),
                    server.search_all_msg_handler
                )
                all_other_msg = server.get_handler(
                    _conn.db_conn,
                    server.get_new_msg(rec_msg.token),
                    server.search_old_msg_handler
                )
            # # protocol might be changed to list, since it return message as dict
            all_msg = server.organize_allmsg(all_self_msg, all_other_msg)
            response = server.message_request_response(all_msg)
            print("response:", response)
            server.write_msg(_conn, response)

        elif rec_msg.directmessage == "new":
            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                # search for new message list
                new_msg = server.get_handler(
                    _conn.db_conn,
                    server.get_new_msg(rec_msg.token),
                    server.search_new_msg_handler
                )
            #pack new message list by protocol and send it back
            response = server.message_request_response(new_msg)
            print("response:", response)
            server.write_msg(_conn, response)
            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                server.execute_sql_statement(
                    _conn.db_conn, server.reset_new_msg(rec_msg.token)
                )
        else:
            #store the new message send by user as user's all_self_msg
            token = rec_msg.token
            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                #search for all message list
                all_msg = server.get_handler(
                    _conn.db_conn,
                    server.get_all_self_msg(token),
                    server.search_all_msg_handler
                )
            all_msg.append(rec_msg.directmessage)
            all_msg = server.response(all_msg)
            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                server.execute_sql_statement(
                    _conn.db_conn, server.update_all_self_msg(token, all_msg)
                )

                # store the new message send by user as the receiver's all_other_msg
                sender = server.execute_sql_statement(
                _conn.db_conn, server.search_user(token = token)
                )[0][1]
            #use protocol to format message in given way
            other_msg = server.organize_directmsg(
                rec_msg.directmessage["entry"],
                sender,
                rec_msg.directmessage["timestamp"]
            )
            recipient = rec_msg.directmessage['recipient']

            # use db_lock to avoid concurrent search or update of database in multithread
            with db_lock:
                recipient_info = server.execute_sql_statement(
                    _conn.db_conn, server.search_user(username = recipient)
                )
                if recipient_info:
                    recipient_token = recipient_info[0][0]
                    all_other_msg = server.get_handler(
                        _conn.db_conn,
                        server.get_new_msg(token = recipient_token),
                        server.search_all_msg_handler
                    )
                    all_other_msg.append(other_msg)
                    all_other_msg = server.response(all_other_msg)

                    # update all_other_msg back to the recipient's all_other_msg
                    server.execute_sql_statement(
                        _conn.db_conn,
                        server.update_all_other_msg(token, all_other_msg)
                    )
                    server.execute_sql_statement(
                        _conn.db_conn, server.add_new_msg(token)
                    )

            response = server.message_sent_response()
            print("response", response)
            server.write_msg(_conn, response)

def listen_client(_conn: Connection, address, shutdown_event):
    """
    main loop body of server, listen client message and
    extract it from json string to dictionary, then use
    function message_exchange to handle the message and
    send response
    """
    print(f"\nThread started for {threading.current_thread().name}")
    print(f"client connected from {address[0]}")
    try:
        while not shutdown_event.is_set():
            try:
                rec_msg = server.listen(_conn)
                if rec_msg == '':
                    print(f"Client {address[0]} disconnected peacefully")
                    break
                rec_msg = server.extract_client_msg(rec_msg)
                print(f"Received message from {address[0]}: {rec_msg}")
                message_exchange(rec_msg, _conn)
            except socket.timeout:
                continue
            except (ConnectionResetError, ConnectionAbortedError):
                print(f"Client {address[0]} connection lost abruptly.")
                break
    except Exception as exc:
        print("Exception: ", exc)
    finally:
        server.disconnect(_conn)
        print(f"Thread stopped for {threading.current_thread().name}\n")

def start_server(host_address, host_port):
    """
    body code of starting the server
    """
    db_conn = server.db_connect(Path(".") / "server/chat_database.db")
    shutdown_event = threading.Event()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((host_address, host_port))
        srv.listen()
        print(f"simple chat server listening on IP: {host_address} and port {host_port}")
        srv.settimeout(15)
        with ThreadPoolExecutor(max_workers = 15) as executor:
            try:
                while not shutdown_event.is_set():
                    try:
                        connection, address = srv.accept()
                        # pack connection to a namedtuple
                        _conn = server.init(connection, db_conn)
                        _conn.socket.settimeout(15)
                        executor.submit(listen_client, _conn, address, shutdown_event)
                    except socket.timeout:
                        continue
                    except Exception as exc:
                        print(f"Main loop exception: {exc}")
                        time.sleep(0.1)
            except KeyboardInterrupt:
                print("Stopping server\n")
            finally:
                shutdown_event.set()
        print("Server shutdown complete")

if __name__ == '__main__':
    main()
