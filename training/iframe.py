import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
driver.get('https://www.linkedin.com/')
time.sleep(1)

# to locate the iframe
google_frame = driver.find_element('xpath','//iframe[allow="identity-credentials-get"]')

#switch the driver to the iframe
driver.switch_to.frame(google_frame)


# to perform the operation of the iframe
driver.find_eleemnt('xpath','span[id="button-label"]').click()

#swicth back to the parent frame
driver.switch_to.parent_frame()
time.sleep(1)
