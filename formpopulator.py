from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FormPopulator:
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)


    def populate_form(self, address, price, link):
        try:
            driver = webdriver.Chrome(options=self.chrome_options)
            wait = WebDriverWait(driver, 20)
            driver.get(url="https://docs.google.com/forms/d/e/1FAIpQLScM626MfadZNGuso26Af2lGTVUrN4VwAaogNN4q1imkVQiCeQ/viewform")
            wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'))).send_keys(address)
            wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'))).send_keys(price)
            wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'))).send_keys(link)
            submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span')))
            submit_button.click()
            wait.until(EC.staleness_of(submit_button))
            driver.quit()
        except TimeoutError:
            print(f"Something went wrong! {address} property needs to be added to the form!")