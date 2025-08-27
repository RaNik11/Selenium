from time import sleep
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.set_window_size(720, 1080)
def test_open_cats():
    driver.get("https://suninjuly.github.io/cats.html")
    page_header =driver.find_element(By.CSS_SELECTOR, "[class='jumbotron-heading']")
    assert page_header.text == "Cats memes"

sleep(3)




print("its done")
driver.quit()