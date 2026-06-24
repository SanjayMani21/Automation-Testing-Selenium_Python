from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:


    #Locators : 

    USERNAME_BOX = (By.ID, "user-name")
    PASSWPRD_BOX = (By.ID, "password")
    LOGIN_BTN = (By.ID,"login-button")
    ERROR = (By.XPATH, "//h3[@data-test='error']")
    HAMBURGER_BTN = (By.ID,'react-burger-menu-btn')
    LOGOUT_BTN = (By.ID,'logout_sidebar_link')
    


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver,10)



    def login(self,username,password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_BOX)).send_keys(username)
        self.wait.until(EC.visibility_of_element_located(self.PASSWPRD_BOX)).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN)).click()

    def get_error(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text
        

    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.HAMBURGER_BTN)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_BTN)).click()
        return self.wait.until(EC.visibility_of_element_located(self.LOGIN_BTN)).is_displayed()
        