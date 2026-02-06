# @pytest.fixture(autouse=True)
# def greet():
#     print("good morning")           #setup
#     yield
#     print("good evening")              #teardown
#
# def test_login():
#     print("executing login")
#
# def test_logout():
#     print("executing logout")
# import pytest
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# @pytest.fixture(scope='class')
# def setup():
#     driver = webdriver.Chrome(opts)
#     driver.get("https:/demowebshop.tricentis.com")
#     time.sleep(2)
#     yield driver
#     driver.close()
#
# # class TestRegister():
# #     def test_reg(self, setup):
# #        setup.find_element('xpath', )
