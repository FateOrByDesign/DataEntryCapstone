from webscraper import WebScraper
from formpopulator import FormPopulator


def main():
    scraper = WebScraper()
    scraper.scrape_data()
    # get hold of all the property address, links and prices
    addresses = scraper.address_of_all_properties
    links = scraper.links_of_all_properties
    prices = scraper.prices_of_all_properties
    num_of_properties = len(addresses)

    populator = FormPopulator()
    for i in range(num_of_properties):
        populator.populate_form(addresses[i], prices[i], links[i])


if __name__ == "__main__":
    main()