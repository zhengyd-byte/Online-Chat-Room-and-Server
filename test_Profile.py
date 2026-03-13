"""
This module is using for run unittests of ds_protocol
"""
import unittest
from Profile import Profile
import ds_messenger


class TestCases(unittest.TestCase):
    """
    class to run unittest
    """
    def test_save_r_message(self):
        """
        Test on method save_r_message()
        """
        profile = Profile()
        list_response = 1
        profile.save_r_message(list_response)

        

    def test_save_s_message(self):
        """
        Test on method save_s_message()
        """
        profile = Profile()
        profile.save_s_message("1", "dong") 

        assert profile.friend == ["dong"]
        assert "dong" in profile.s_message.keys()
        assert profile.s_message["dong"][0]["entry"] == "1"


if __name__ == '__main__':
    unittest.main()
