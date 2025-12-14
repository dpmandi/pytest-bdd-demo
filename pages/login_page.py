from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    # 定位器
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "loginBtn")
    WELCOME_MESSAGE = (By.CLASS_NAME, "welcome-msg")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-msg")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://example.com/login"

    def open(self):
        """打开登录页面"""
        self.driver.get(self.url)

    def login(self, username, password):
        """执行登录操作"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def enter_username(self, username):
        """输入用户名"""
        self.send_keys(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        """输入密码"""
        self.send_keys(self.PASSWORD_INPUT, password)

    def click_login(self):
        """点击登录按钮"""
        self.click(self.LOGIN_BUTTON)

    def get_welcome_message(self):
        """获取欢迎消息"""
        return self.get_text(self.WELCOME_MESSAGE)

    def get_error_message(self):
        """获取错误消息"""
        return self.get_text(self.ERROR_MESSAGE)