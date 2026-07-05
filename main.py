"""

"""
import socket
import server


if __name__ == '__main__':
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.bind((HOST, PORT))
        srv.listen()

        while True:
            connection, address = srv.accept()
            with connection:
                print()
                #pack connection to namedtuple
                _conn = server.connection.init(connection)

                while True:
                    rec_msg = server.connection.listen(_conn)
                    

                print("client disconnected")




