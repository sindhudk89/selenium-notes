import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.get('https://qmetry360.com/')
driver.maximize_window()
time.sleep(1)
driver.find_element('xpath','//input[@type="email"]').send_keys("sindhu_k@trigent.com")
driver.find_element('xpath','//input[@type="password"]').send_keys("Qmetrix@2025")
driver.find_element('xpath','//button[@type="submit"]').click()
driver.find_element('xpath','//span[text()="Trigent"]')
