from webscraper import WebScraper


def main():
    scraper = WebScraper()
    scraper.scrape_data()
    # get hold of all the property address, links and prices
    address = scraper.address_of_all_properties
    links = scraper.links_of_all_properties
    prices = scraper.prices_of_all_properties

if __name__ == "__main__":
    main()