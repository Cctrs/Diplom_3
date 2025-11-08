from selenium import webdriver
import random
import string


class WebdriverFactory: 
    
    @staticmethod 
    def get_webdriver(browser_name): 

        if browser_name == "firefox": 
            return webdriver.Firefox() 
        elif browser_name == "chrome": 
            return webdriver.Chrome()
        else:
            raise ValueError
        

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string