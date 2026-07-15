"""
This module provides classes and methods to connect to DSU server
and send direct methods to other users
"""

import ds_client as Client
import ds_protocol as Protocol

PORT = 2021


class DirectMessage:
    """
    This class is use to store data from DSU server response
    """
    def __init__(self, recipient=None, message=None, timestamp=None):
        self.recipient = recipient
        self.message = message
        self.timestamp = timestamp


class DirectMessenger:
    """
    This class provides method to connect to DSU server and send
    direct message to other users
    """
    def __init__(self, dsuserver=None, username=None, password=None):
        self.dsuserver = dsuserver
        self.username = username
        self.password = password
        try:
            _conn = self.connect_server()

            join_msg = Protocol.join(self.username, self.password)

            Client.write_command(_conn, join_msg)
            resp = Client.get_response(_conn)
            if resp.type == "ok":
                self.token = resp.token
            else:
                self.token = None
            Client.disconnect(_conn)
        except KeyError as exc:
            raise KeyError from exc
        except Client.DsuServerError as exc:
            raise Client.DsuServerError from exc

    def send(self, message: str, recipient: str) -> bool:
        """
        This method send a direct message to other users, return a Boolean
        to show is the message successfully sent or not
        """
        try:
            _conn = self.connect_server()
            if _conn is None:
                return False
            if self.token is None:
                return False

            if not message.isspace() and len(message) > 0:
                post_msg = Protocol.direct_message(self.token,
                                                   message, recipient)

                Client.write_command(_conn, post_msg)
                resp = Client.get_direct_response(_conn)
                print(resp.message)
                Client.disconnect(_conn)

                if resp.type == "ok":
                    return True
                return False

            print("Message can't be empty\n")
            return False

        except Client.DsuServerError:
            return False

    def retrieve_new(self) -> list:
        """
        This method send a request to retrieve new message send by
        others and return a list of DirectMessage objects
        """
        directmessage_list = []
        _conn = self.connect_server()
        if _conn is None:
            return None
        if self.token is None:
            return None

        msg = Protocol.new_message(self.token)
        Client.write_command(_conn, msg)
        resp = Client.get_direct_response(_conn)
        print("new message retrieved")
        Client.disconnect(_conn)

        for message in resp.message:
            directmessage = DirectMessage(recipient=message["from"],
                                          message=message["message"],
                                          timestamp=message["timestamp"])
            directmessage_list.append(directmessage)
        return directmessage_list

    def retrieve_all(self) -> list:
        """
        This method send a request to retrieve all message send by
        others and return 2 list of DirectMessage objects
        """
        self_directmsg_list = []
        other_directmsg_list = []
        _conn = self.connect_server()
        if _conn is None:
            return None
        if self.token is None:
            return None

        msg = Protocol.all_message(self.token)
        Client.write_command(_conn, msg)
        resp = Client.get_direct_response(_conn)
        print("all message retrieved")
        Client.disconnect(_conn)

        for message in resp.message["self_msg"]:
            directmessage = DirectMessage(recipient=message["recipient"],
                                          message=message["entry"],
                                          timestamp=message["timestamp"])
            self_directmsg_list.append(directmessage)
        for message in resp.message["other_msg"]:
            directmessage = DirectMessage(recipient = message["from"],
                                          message = message["message"],
                                          timestamp = message["timestamp"])
            other_directmsg_list.append(directmessage)
        return self_directmsg_list, other_directmsg_list

    def connect_server(self):
        """
        This method establish a connection with DSU server by given
        server address and port
        """
        client = Client.start_client(self.dsuserver, PORT)
        if client is None:
            raise Client.DsuServerError
        _conn = Client.init(client)
        print(f"client connected to {self.dsuserver} on port {PORT}\n")
        return _conn


if __name__ == "__main__":
    profile = DirectMessenger(dsuserver="clotho.ics.uci.edu",
                              username="_Dong", password="Djc122436480.")
    print(profile.token)
    profile2 = DirectMessenger(dsuserver="clotho.ics.uci.edu",
                               username="_test_user42",
                               password="Djc122436480.")
    profile3 = DirectMessenger(dsuserver="clotho.ics.uci.edu",
                               username="HRLMS",
                               password="1234")

    # profile.send(message="1", recipient="HRLMS")

    # list_message = profile2.retrieve_all()
    # for i in list_message:
    #     print(i.recipient, i.timestamp, i.message)

    list_message = profile3.retrieve_all()
    for i in list_message:
        print(i.recipient, i.timestamp, i.message)
    list_message = profile2.retrieve_all()
    for i in list_message:
        print(i.recipient, i.timestamp, i.message)
