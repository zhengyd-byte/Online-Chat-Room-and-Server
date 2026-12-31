"""
This module is using for run unittests of ds_protocol
"""
import unittest
from Profile import Profile
import ds_messenger as dsm


class TestCases(unittest.TestCase):
    """
    class to run unittest
    """
    def test_save_r_message(self):
        """
        Test on method save_r_message()
        """
        storage = Profile()
        profile = dsm.DirectMessenger(dsuserver="clotho.ics.uci.edu",
                                      username="HRLMS",
                                      password="1234")
        result = profile.retrieve_all()
        storage.save_r_message(result)
        assert storage.r_message["_Dong"][0].get_time() == "1773436863.43474"
        assert storage.r_message["_Dong"][0].get_entry() == "1"
        assert storage.friend == ["_Dong"]

    def test_save_s_message(self):
        """
        Test on method save_s_message()
        """
        profile = Profile()
        profile.save_s_message("1", "dong")

        assert profile.friend == ["dong"]
        for key in profile.s_message:
            assert "dong" == key
        assert profile.s_message["dong"][0]["entry"] == "1"


if __name__ == '__main__':
    unittest.main()
