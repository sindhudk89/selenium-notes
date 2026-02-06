import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.get('https://demowebshop.tricentis.com/')
time.sleep(1)

parent_handle = driver.current_window_handle

driver.find_element('xpath',)
