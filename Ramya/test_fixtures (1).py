# def outer(func):                    ## after execution of @outer, func --> addition
#     def wrapper(*args, **kwargs):
#         print("Good morning")
#         func(*args, **kwargs)       ## addition(1, 2)
#     return wrapper          ## return takes the wrapper address, gives the value to the func call and gets out of the function
#
#
# @outer          ## addition = outer(addition)           ##  after return --> addition --> wrapper address
# def addition(a, b):
#     print(a + b)
#
# addition(1, 2)                  ## wrapper(1, 2)
# addition(10, -10)                  ## wrapper(10, -10)

####################################################################################################3

# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good morning")
#         func(*args, **kwargs)
#     return wrapper
#
# @outer
# def test_login():
#     print("login executing")
#
# @outer
# def test_logout():
#     print("logout executing")
#
# ## collected 2 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSED


####################################################################################################3
import pytest

#
# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 2 items
# ## test_fixtures.py::test_login        Good morning        login executing     PASSED
# ## test_fixtures.py::test_logout       Good morning        logout executing    PASSED


###################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::test_signup                       signup executing    PASSED
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSED

# ###################################################################################################
#
# @pytest.fixture()
# def greet():
#     print("Good morning")       ## pre-task
#     yield
#     print("Good evening")       ## post-task
#
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup(greet):
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSEDGood evening
# ## test_fixtures.py::test_signup   Good morning        signup executing    PASSEDGood evening
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSEDGood evening
#


###################################################################################################

@pytest.fixture()
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

def test_login(greet):
    print("login executing")

def test_signup(greet):
    print("signup executing")

def test_logout(greet):
    print("logout executing")

## collected 3 items
## test_fixtures.py::test_login    Good morning        login executing     PASSEDGood evening
## test_fixtures.py::test_signup   Good morning        signup executing    PASSEDGood evening
## test_fixtures.py::test_logout   Good morning        logout executing    PASSEDGood evening

'''
NOTE    :   The operations before yield will be executed before the execution of the test function
            The operations after yield will be executed after the execution of the test function
'''

###################################################################################################

@pytest.fixture(autouse=True)
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

def test_login():
    print("login executing")

def test_signup():
    print("signup executing")

def test_logout():
    print("logout executing")

## collected 3 items
## test_fixtures.py::test_login    Good morning        login executing     PASSEDGood evening
## test_fixtures.py::test_signup   Good morning        signup executing    PASSEDGood evening
## test_fixtures.py::test_logout   Good morning        logout executing    PASSEDGood evening

'''
When we give autouse=True, the fixture will be applied for each and every test_funct present in that module
'''

###################################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# @pytest.fixture(autouse=True)
# def display():
#     print("Hi all")
#     yield
#     print("Bye all")
#
# def test_login():
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Hi all      Good morning        login executing     PASSEDGood evening      Bye all
# ## test_fixtures.py::test_signup   Hi all      Good morning        signup executing    PASSEDGood evening      Bye all
# ## test_fixtures.py::test_logout   Hi all      Good morning        logout executing    PASSEDGood evening      Bye all


###################################################################################################

@pytest.fixture()
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

class TestSample:

    def test_login(self, greet):
        print("login executing")

    def test_signup(self ,greet):
        print("signup executing")

    def test_logout(self, greet):
        print("logout executing")

## collected 3 items
## test_fixtures.py::TestSample::test_login        Good morning        login executing     PASSEDGood evening
## test_fixtures.py::TestSample::test_signup       Good morning        signup executing    PASSEDGood evening
## test_fixtures.py::TestSample::test_logout       Good morning        logout executing    PASSEDGood evening

###################################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::TestSample::test_login        Good morning        login executing     PASSEDGood evening
# ## test_fixtures.py::TestSample::test_signup       Good morning        signup executing    PASSEDGood evening
# ## test_fixtures.py::TestSample::test_logout       Good morning        logout executing    PASSEDGood evening


###################################################################################################

# @pytest.fixture(autouse=True, scope='class')
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
#
# ## collected 3 items
# ## test_fixtures.py::TestSample::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::TestSample::test_signup                       signup executing    PASSED
# ## test_fixtures.py::TestSample::test_logout                       logout executing    PASSEDGood evening

###################################################################################################

# @pytest.fixture(autouse=True, scope='class')
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# class TestDisplay:
#
#     def test_gmail(self):
#         print("gmail executing")
#
#     def test_outlook(self):
#         print("outlook executing")
#
#     def test_yahoo(self):
#         print("yahoo executing")
#
#
# ## collected 6 items
# ## test_fixtures.py::TestSample::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::TestSample::test_signup                       signup executing    PASSED
# ## test_fixtures.py::TestSample::test_logout                       logout executing    PASSEDGood evening
# ## test_fixtures.py::TestDisplay::test_gmail   Good morning        gmail executing     PASSED
# ## test_fixtures.py::TestDisplay::test_outlook                     outlook executing   PASSED
# ## test_fixtures.py::TestDisplay::test_yahoo                       yahoo executing     PASSEDGood evening

###################################################################################################

'''
apply fixture only for 1 class out of 2 classes.
Remove autose=True, give the name of the fixture as a parameter for the test_methods
'''

@pytest.fixture(scope='class')
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

class TestSample:

    def test_login(self):
        print("login executing")

    def test_signup(self):
        print("signup executing")

    def test_logout(self):
        print("logout executing")

class TestDisplay:

    def test_gmail(self, greet):
        print("gmail executing")

    def test_outlook(self, greet):
        print("outlook executing")

    def test_yahoo(self, greet):
        print("yahoo executing")

## collected 6 items
## test_fixtures.py::TestSample::test_login                    login executing     PASSED
## test_fixtures.py::TestSample::test_signup                   signup executing    PASSED
## test_fixtures.py::TestSample::test_logout                   logout executing    PASSED
## test_fixtures.py::TestDisplay::test_gmail   Good morning    gmail executing     PASSED
## test_fixtures.py::TestDisplay::test_outlook                 outlook executing   PASSED
## test_fixtures.py::TestDisplay::test_yahoo                   yahoo executing     PASSEDGood evening

###################################################################################################

# @pytest.fixture(autouse=True, scope='module')
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# class TestDisplay:
#
#     def test_gmail(self):
#         print("gmail executing")
#
#     def test_outlook(self):
#         print("outlook executing")
#
#     def test_yahoo(self):
#         print("yahoo executing")
#
# ## collected 6 items
# ## test_fixtures.py::TestSample::test_login    Good morning    login executing     PASSED
# ## test_fixtures.py::TestSample::test_signup                   signup executing    PASSED
# ## test_fixtures.py::TestSample::test_logout                   logout executing    PASSED
# ## test_fixtures.py::TestDisplay::test_gmail                   gmail executing     PASSED
# ## test_fixtures.py::TestDisplay::test_outlook                 outlook executing   PASSED
# ## test_fixtures.py::TestDisplay::test_yahoo                   yahoo executing     PASSEDGood evening

###################################################################################################

@pytest.fixture(autouse=True, scope='session')
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

class TestSample:

    def test_login(self):
        print("login executing")

    def test_signup(self):
        print("signup executing")

    def test_logout(self):
        print("logout executing")

class TestDisplay:

    def test_gmail(self):
        print("gmail executing")

    def test_outlook(self):
        print("outlook executing")

    def test_yahoo(self):
        print("yahoo executing")








































