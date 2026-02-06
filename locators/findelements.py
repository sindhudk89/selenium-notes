'''
wap to enter the data for the textboxes present in demo.html
'''

# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option ("detach"   , True)
# driver = webdriver.Chrome(opts)
# driver.get(r'C:\Users\sindhu_k\PycharmProjects\selenium_training\locators\demo.html')
# time.sleep(1)
# driver.maximize_window()
# time.sleep(1)
# all_textboxes = driver.find_elements('xpath', '//input[@name="fname"]')   ## list of web-elements
# # ## [wb1, wb2, wb3, wb4, wb5, wb6, wb7, wb8, wb9]
# print(all_textboxes)
#
# data_list = ['sindhu', 'bindu', 'indu', 'aadhya', 'adithi', 'cherry', 'siya', 'mili', 'lucky']
#
# for textbox,data in zip(all_textboxes, data_list):
#     textbox.send_keys(data)

'''
wap to enter the data for the textboxes present in demo.html
'''

# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\sindhu_k\PycharmProjects\selenium_training\locators\demo.html')
# time.sleep(2)
# all_checkbox = driver.find_elements('xpath', '//input[@type="checkbox"]')
#
# for checkbox in all_checkbox:
#     checkbox.click()\

#----------------------------------------------------------
'''
wap to fetch the elements present in the footer of https://demowebshop.tricentis.com/
'''
# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
# driver.get("https://demowebshop.tricentis.com")
# time.sleep(1)
# footer_element = driver.find_elements('xpath', '//div[@class="footer-menu-wrapper"]//a')
# time.sleep(1)
#
# for footer in footer_element:
#     print(footer.text)

'''
wap to fetch the elements present in the categories section of https://demowebshop.tricentis.com/
'''
# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver= webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com')
# time.sleep(1)
# all_categories = driver.find_elements('xpath', '//div[@class="block block-category-navigation"]//a')
# time.sleep(1)
#
# for category in all_categories:
#     print(category.text)

'''
wap to print all the popular searches in myntra-need to check in class
'''
# import time
# from selenium import webdriver
# opts= webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver= webdriver.Chrome(opts)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# popular_searches = driver.find_elements('xpath', '//div[@class="desktop-pSearchlinks"]/a')
# time.sleep(2)
#
# for search in popular_searches:
#     print(search.text)
##--------------------------
'''
wap to print the colors available for adidas original shoes in https://www.myntra.com/
'''
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# driver.maximize_window()
# driver.find_element('xpath', '//input[@placeholder="Search for products, brands and more"]').send_keys('adidas originals')
# time.sleep(2)
# driver.find_element('xpath','//span[@class="myntraweb-sprite desktop-iconSearch sprites-search"]').click()
# time.sleep(2)
# shoes_colour= driver.find_elements('xpath', ' (//div[@class="vertical-filters-filters"][2])//li')
#
# for colour in shoes_colour:
#     print(colour.text)

'''
wap to print the menu items of the items available in domino's pizza in https://www.zomato.com/bangalore/delivery 

# '''
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.zomato.com/bangalore/delivery ')
# time.sleep(2)
# driver.find_element('xpath', '//p[text()="Pizza"]').click()
# time.sleep(1)
# driver.find_element('xpath','//img[@alt="Restaurant Card"]').click()
# time.sleep(1)
# print(Pizza menu.text)

'''
wap to print the shoe name and shoe price of adidas original shoes in myntra
'''
# import time
# from selenium import webdriver
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option('detach', True)
# driver = webdriver.Chrome(opts)
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# driver.maximize_window()
# driver.find_element('xpath', '//input[@placeholder="Search for products, brands and more"]').send_keys('adidas originals')
# time.sleep(2)
# driver.find_element('xpath','//span[@class="myntraweb-sprite desktop-iconSearch sprites-search"]').click()
# time.sleep(2)
# shoes_name= driver.find_element('xpath', '//h4[text()="Printed Messenger Bag"]')


''' 
wap to fetch all the recommended movies in https://in.bookmyshow.com/ 
'''
import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver = webdriver.Chrome(opts)
driver.get('https://in.bookmyshow.com/')
time.sleep(2)
driver.maximize_window()

driver.find_element('xpath', '//input[@placeholder="Search for your city"]').send_keys("bengaluru")
time.sleep(1)
driver.find_element('xpath','//span[@class="sc-l1gb9f-5 laYnLG"]').click()
time.sleep(1)
driver.find_element('xpath', '//div[@class="sc-5d56x9-0 hIDoFD"]').click()
time.sleep(1)
recom_movies= driver.find_elements('xpath','//h2[text()="Recommended Movies"]')
print(recom_movies)

movie_list = ['Dhurandar', 'Mark', '45', 'Avatar','Jana Nayagan']

for movies,data in zip(recom_movies, movie_list):
     movies.send_keys(data)





'''

https://in.bookmyshow.com/explore/home/bengaluru
'''





