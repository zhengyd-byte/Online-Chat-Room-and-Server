# openweather.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provides class and methods to access OpenWeather API
"""

from WebAPI import WebAPI


class OpenWeather(WebAPI):
    """
    This class provides methods to access OpenWeather API
    """
    def __init__(self, zipcode: str = "92697", ccode: str = "US") -> None:
        super().__init__()
        self.zipcode = zipcode
        self.ccode = ccode
        self.response = {}

    def load_data(self) -> None:
        url = ("http://api.openweathermap.org/data/2.5/weather?"
               f"zip={self.zipcode},{self.ccode}&appid={self.apikey}")

        r_obj = self._download_url(url)
        if r_obj is not None:
            print()
            self.response["temperature"] = r_obj["main"]["temp"]
            self.response["longitude"] = r_obj["coord"]["lon"]
            self.response["latitude"] = r_obj["coord"]["lat"]
            self.response["description"] = r_obj["weather"][0]["description"]
            self.response["humidity"] = r_obj["main"]["humidity"]
            self.response["city"] = r_obj["name"]

    def transclude(self, message: str) -> str:
        new_message = message
        if "@weather" in message:
            new_message = message.replace("@weather",
                                          self.response["description"])

        if "@temperature" in message:
            temperature = str(round(self.response["temperature"]
                                    - 273.15, 2)) + "°C"
            new_message = message.replace("@temperature", temperature)

        if "@coordinate" in message:
            coordinate = (str(self.response["latitude"]) + "°N, "
                          + str(self.response["longitude"]) + "°W")
            new_message = message.replace("@coordinate", coordinate)

        if "@humidity" in message:
            humidity = str(self.response["humidity"]) + "%"
            new_message = message.replace("@humidity", humidity)

        if "@city" in message:
            new_message = message.replace("@city", self.response["city"])
        return new_message
