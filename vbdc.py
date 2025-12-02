from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument('--headless')      
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.get("https://vbdc.jaiminisoftware.com/")

username_input = driver.find_element(By.XPATH, '//*[@id="txtUserName"]')
username_input.send_keys("DR NEMISH")

password_input = driver.find_element(By.XPATH, '//*[@id="txtPassword"]')
password_input.send_keys("78910")

driver.find_element(By.XPATH, '//*[@id="btnLogin"]/i').click()

time.sleep(10)

# with this code - the window closes on its own - it doesnt stay open

driver.find_element(By.XPATH , '//*[@id="inlineCheckbox1"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox2"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox3"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox4"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox5"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox6"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox7"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox8"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox9"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox10"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox17"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox18"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox19"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox20"]').click()
driver.find_element(By.XPATH , '//*[@id="inlineCheckbox22"]').click()


driver.find_element(By.XPATH, '//*[@id="btnSave"]').click()


time.sleep(30)
