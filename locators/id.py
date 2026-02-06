'''
id  :   "id" is an attribute which is also a locator.
        So, whenever we have "id" attribute, we will go for "id" locator
        id is unique
'''




# ## Eg1
#import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
# username = driver.find_element("id", "user-name")
# print(username)         ## web-element
# password = driver.find_element("id", "password")
# print(password)         ## web-element
# username.send_keys('standard_user')
# password.send_keys('secret_sauce')

##--------------------------------------------------------------------------
# ## instead of printing like username we can use below code
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
# driver.find_element("id", "user-name").send_keys('standard_user')
# time.sleep(1)
# driver.find_element("id", "password").send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element("id", "login-button").click()
# time.sleep(3)
# driver.find_element("id", "react-burger-menu-btn").click()
# time.sleep(2)
# driver.find_element( "id","logout_sidebar_link").click()

# ################################################################################################
#
# ## Eg2
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# driver.find_element("id", "name").send_keys('Sanchita')
# time.sleep(1)
# driver.find_element("id", "email").send_keys("sanchita@gmail.com")
# time.sleep(1)
# driver.find_element("id", "phone").send_keys("9874563210")
# time.sleep(1)
# driver.find_element("id", "textarea").send_keys("Bengaluru")
# time.sleep(1)
# driver.find_element("id", "female").click()
# time.sleep(1)
# driver.find_element("id", "friday").click()

#----------------------------------------------------------------------------
# import time
#
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach" , True)
# driver = webdriver.Chrome(opts)
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# driver.find_element(  "id", "name" ).send_keys("sindhu")
# time.sleep(1)
# driver.find_element( "id", "email" ).send_keys("sindhu@gmail.com")
# time.sleep(1)
# driver.find_element( "id", "phone" ).send_keys("8197799176")
# time.sleep(1)
# driver.find_element( "id", "textarea" ).send_keys("bengaluru")
# time.sleep(1)
# driver.find_element( "id", "female" ).send_keys("").click()
# time.sleep(1)


