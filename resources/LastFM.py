# lastfm.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provides class and method to access LastFM API
"""

from WebAPI import WebAPI


class LastFM(WebAPI):
    """
    This class provides methods to access LastFM API
    """
    def __init__(self, artist: str = "radiohead",
                 album: str = "the%20bends") -> None:
        super().__init__()
        self.artist = artist
        self.album = album
        self.toptags = []

    def load_data(self) -> None:
        url = ("https://ws.audioscrobbler.com/2.0/"
               f"?method=album.gettoptags"
               f"&artist={self.artist}&album={self.album}"
               f"&api_key={self.apikey}&format=json")
        r_obj = self._download_url(url)
        if r_obj is not None:
            for tags in r_obj["toptags"]["tag"]:
                self.toptags.append(tags["name"])

    def transclude(self, message: str) -> str:
        new_message = message
        if "@lastfm" in message:
            tag = ""
            for i, tags in enumerate(self.toptags):
                tag += tags
                if i != len(self.toptags) - 1:
                    tag += ", "
            new_message = message.replace("@lastfm", tag)
        return new_message
