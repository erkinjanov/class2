import requests
from bs4 import BeautifulSoup



class BaseParser:
    def __init__(self):
        self.BASE_URL = 'https://upl.uz'

    def get_soup(self, url):
        response = requests.get(url).text
        return BeautifulSoup(response, 'html.parser')
