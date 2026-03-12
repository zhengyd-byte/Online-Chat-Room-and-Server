"""
This module is using for run unittests of ds_protocol
"""
import unittest
import json
import ds_protocol


class TestCases(unittest.TestCase):
    """
    class to run unittest
    """
    def test_join(self):
        """
        testing on function join()
        """
        username = "dong"
        password = "123"
        json_obj = ds_protocol.join(username, password)
        assert json_obj == json.dumps({"join": {"username": username,
                                                "password": password, "token": ""}})

    def test_post(self):
        """
        testing on function post()
        """
        token = "1145141919810"
        post = "Hello World!"
        json_obj = ds_protocol.post(token, post)
        message = json.loads(json_obj)
        timestamp = message["post"]["timestamp"]
        assert json_obj == json.dumps({"token": token,
                                       "post": {"entry": post, "timestamp": timestamp}})

    def test_bio(self):
        """
        testing on function bio()
        """
        token = "1145141919810"
        bio = "Hello World!"
        json_obj = ds_protocol.bio(token, bio)
        message = json.loads(json_obj)
        timestamp = message["bio"]["timestamp"]
        assert json_obj == json.dumps({"token": token, "bio":
                                       {"entry": bio, "timestamp": timestamp}})

    def test_direct_message(self):
        """
        testing on function direct_message()
        """
        token = "1145141919810"
        direct_message = "Hello World!"
        recipient = "ohhimark"

        json_obj = ds_protocol.direct_message(token, direct_message, recipient)
        message = json.loads(json_obj)
        timestamp = message["directmessage"]["timestamp"]
        assert json_obj == json.dumps({"token": token,
                                       "directmessage":
                                       {"entry": direct_message,
                                        "recipient": recipient,
                                        "timestamp": timestamp}})

    def test_new_message(self):
        """
        testing on function new_message()
        """
        token = "1145141919810"

        message = ds_protocol.new_message(token)
        assert message == json.dumps({"token": token, "directmessage": "new"})

    def test_all_message(self):
        """
        testing on function all_message()
        """
        token = "1145141919810"

        message = ds_protocol.all_message(token)
        assert message == json.dumps({"token": token, "directmessage": "all"})


if __name__ == '__main__':
    unittest.main()
