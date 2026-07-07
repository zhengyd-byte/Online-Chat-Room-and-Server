"""
This module is the main body to start the server
"""
import socket
import threading
import server


def main():
    """
    get current IP address and start the server
    """
    hostname = socket.gethostname()
    IPAddr = socket.gethostbyname(hostname)
    start_server(IPAddr, 2021)

def listen_client(_conn: Connection, address) -> bool:
    print(f"client connected from {address[0]}")
    while True:
        rec_msg = server.connection.listen(_conn)
        # check and send response back to client
        try:
            print(rec_msg)
            
        except:
            break
    print("client disconnected")
    _conn.socket.close()
    return False

def start_server(host_address, host_port):
    """
    body code of starting the server
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind((host_address, host_port))
        client_number = int(input(
            "Please input the number of clients supported by this server: "))
        srv.listen(client_number)
        print(f"simple chat server listening on IP: {host_address} and "
              f"port {host_port} with {client_number} clients available")

        while True:
            connection, address = srv.accept()
            # pack connection to a namedtuple
            _conn = server.connection.init(connection)
            _conn.socket.settimeout(120)
            threading.Thread(target = listen_client, args = (_conn, address)).start()

if __name__ == '__main__':
    main()




