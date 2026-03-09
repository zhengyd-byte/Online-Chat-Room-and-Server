from OpenWeather import OpenWeather
from LastFM import LastFM
import unittest

OW_API = "2571bd229aca5f24a1f48caab22c7bec"
LFM_API = "f1514e9ac0350e594d7c1acc59adb772"


class TestCases(unittest.TestCase):
    def test_open_weather(self):
        message = "today is @weather"

        open_weather = OpenWeather()
        open_weather.set_apikey(OW_API)
        open_weather.load_data()
        message = open_weather.transclude(message)

        assert message == "today is clear sky"

    def test_last_fm(self):
        message = "I like @lastfm"

        last_fm = LastFM()
        last_fm.set_apikey(LFM_API)
        last_fm.load_data()
        message = last_fm.transclude(message)
        print(message)
        assert message == ("I like alternative rock, "
                          "1995, rock, alternative, 90s, "
                          "radiohead, britpop, favourite albums, "
                          "indie, post-Britpop")

if __name__ == '__main__':
    unittest.main()
