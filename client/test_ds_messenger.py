"""
This module is using for run unittests of ds_protocol
"""
import unittest
import ds_messenger as dsm


class TestCases(unittest.TestCase):
    """
    class to run unittest
    """
    def test_direct_message(self):
        """
        Test the DirectMessage class
        """
        recipient = "dong"
        message = "Hello World!"
        timestamp = 1773094243.528287
        d_message = dsm.DirectMessage(recipient, message, timestamp)
        assert d_message.recipient == recipient
        assert d_message.message == message
        assert d_message.timestamp == timestamp

    def test_direct_messenger(self):
        """
        Test initiate of DirectMessenger class
        """
        dsuserver = "clotho.ics.uci.edu"
        username = "_Dong"
        password = "Djc122436480."
        profile = dsm.DirectMessenger(dsuserver, username, password)
        assert profile.dsuserver == dsuserver
        assert profile.username == username
        assert profile.password == password
        assert profile.token == "bd2f8903-4836-4e45-8df0-3ffb7c8cf3a6"

    def test_send_success(self):
        """
        Test send() method of DirectMessenger class for a success send
        """
        profile = dsm.DirectMessenger(dsuserver="clotho.ics.uci.edu",
                                      username="_Dong",
                                      password="Djc122436480.")
        result = profile.send(message="1", recipient="_test_user42")
        assert result is True

    def test_retrieve_new(self):
        """
        Test retrieve_new() method of DirectMessenger class
        """
        profile = dsm.DirectMessenger(dsuserver="clotho.ics.uci.edu",
                                      username="_Dong",
                                      password="Djc122436480.")
        profile2 = dsm.DirectMessenger(dsuserver="clotho.ics.uci.edu",
                                       username="_test_user42",
                                       password="Djc122436480.")
        profile2.send(message="1", recipient="_Dong")
        list_response = profile.retrieve_new()
        result = list_response[0]
        assert result.recipient == "_test_user42"
        assert result.message == "1"

    def test_retrieve_all(self):
        """
        Test retrieve_all() method of DirectMessenger class
        """
        profile3 = dsm.DirectMessenger(dsuserver="clotho.ics.uci.edu",
                                       username="HRLMS", password="1234")
        list_response = profile3.retrieve_all()
        result = list_response[0]
        assert result.recipient == "_Dong"
        assert result.message == "1"
        assert result.timestamp == "1773436863.43474"


if __name__ == '__main__':
    unittest.main()
