from bs4 import BeautifulSoup
import requests
import lxml
import re

class WebScraper:
    def __init__(self):
        response = requests.get(url="https://appbrewery.github.io/Zillow-Clone/")
        response.raise_for_status()
        self.soup = BeautifulSoup(response.text, "lxml")
        self.address_of_all_properties = []
        self.prices_of_all_properties = []
        self.links_of_all_properties = []

    def scrape_data(self):
        properties = self.soup.find_all("li", class_="ListItem-c11n-8-84-3-StyledListCardWrapper")
        for property in properties:
            address = property.find("address").text.strip()
            self.address_of_all_properties.append(re.sub(r"\s*[|]\s*", ", ", address))
            price = property.select_one("span[data-test='property-card-price']").text
            self.prices_of_all_properties.append(re.split(r"\s*[+/]\s*",price)[0])
            self.links_of_all_properties.append(property.select_one('a[data-test="property-card-link"]').get("href"))
