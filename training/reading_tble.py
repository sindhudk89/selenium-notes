import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)

for i in range (2, 8):
    for j in range (1,5):
        data = driver.find_element('xpath','//table[@name="BookTable"]')
        print(data.text)




