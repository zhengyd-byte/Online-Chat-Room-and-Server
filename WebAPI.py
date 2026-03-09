# webapi.py

# Starter code for assignment 4 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provides general class and methods to access API
"""

from abc import ABC, abstractmethod
import json
import urllib.request
import urllib.error
import http.client


class WebAPI(ABC):
    """
    This class provides general methods to access web API
    """
    def __init__(self):
        super().__init__()
        self.apikey = None

    def _download_url(self, url: str) -> dict:
        response = None
        r_obj = None

        try:
            with urllib.request.urlopen(url) as response:
                json_results = response.read()
                r_obj = json.loads(json_results)

        except urllib.error.HTTPError as e:
            print('Failed to download contents of URL')
            print(f'Status code: {e.code}', end=", ")
            if e.code == 401:
                print("API request failed")
            if e.code == 402:
                print("payment is required")
            if e.code == 403:
                print("request is refused by server")
            if e.code in [404, 503]:
                print("remote API is unavailable")

        except urllib.error.URLError:
            print("URL Error, please check local internet connection")

        except http.client.InvalidURL:
            print("Error, invalid URL, please check API key")

        finally:
            if response is not None:
                response.close()
        return r_obj

    def set_apikey(self, apikey: str) -> None:
        """
        This method set api key as an attribute in the class
        """
        self.apikey = apikey

    @abstractmethod
    def load_data(self):
        """
        abstract method for load_data
        """

    @abstractmethod
    def transclude(self, message: str) -> str:
        """
        abstract method for transclude
        """
