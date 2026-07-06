"""
This module is the main body to start the server
"""
import socket
import server


def main():
    """
    get current IP address and start the server
    """
    hostname = socket.gethostname()
    IPAddr = socket.gethostbyname(hostname)
    start_server(IPAddr, 2021)

def start_server(host_address, host_port):
    """
    body code of starting the server
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind((host_address, host_port))
        srv.listen()
        print(f"simple chat server listening on IP: {host_address} and "
              f"port {host_port}")

        while True:
            connection, address = srv.accept()
            with connection:
                print(f"client connected from {address[0]}")
                # pack connection to a namedtuple
                _conn = server.connection.init(connection)

                while True:
                    rec_msg = server.connection.listen(_conn)
                    # check and send response back to client
                    try:
                        pass
                    except:
                        break
                print("client disconnected")

if __name__ == '__main__':
    main()




