import time
from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(1)

path = r'C:\Users\sindhu_k\PycharmProjects\selenium_training\files\IMG-20251204-WA0009.jpg'
driver.findelement('xpath', ' input[ id="singleFileInput"]').send_keys(path)
