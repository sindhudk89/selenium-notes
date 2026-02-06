'''
css selector    :   To locate the web-elements using any attribute, we go for css selector
                    SYNTAX  :   tagname[attr_name="attr_value"]

'''
import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get("https://www.saucedemo.com/")
time.sleep(2)

driver.find_element("css selector", 'input[placeholder="Username"]').send_keys("standard_user")
time.sleep(1)
driver.find_element("css selector", 'input[placeholder="Password"]').send_keys("secret_sauce")
time.sleep(1)
driver.find_element("css selector", 'input[id="login-button"]').click()
time.sleep(2)



















