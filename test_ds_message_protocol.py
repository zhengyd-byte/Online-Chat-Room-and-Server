import ds_protocol
import unittest
import json
from Profile import Post


class TestCases(unittest.TestCase):
    def test_direct_message(self):
        token = "1145141919810"
        direct_message = "Hello World!"
        recipient = "ohhimark"

        json_obj = ds_protocol.direct_message(token, direct_message, recipient)
        message = json.loads(json_obj)
        timestamp = message["directmessage"]["timestamp"]

        assert json_obj == json.dumps({"token": token, "directmessage": {"entry": "Hello World!", "timestamp": timestamp, "recipient": "ohhimark"}})
        

    def test_new_message(self):
        token = "1145141919810"

        message = ds_protocol.new_message(token)
        assert message == json.dumps({"token": token, "directmessage": "new"})

    def test_all_message(self):
        token = "1145141919810"

        message = ds_protocol.all_message(token)
        assert message == json.dumps({"token": token, "directmessage": "all"})

if __name__ == '__main__':
    unittest.main()
