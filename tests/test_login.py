import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from utils.config import Config

# 加载feature文件
scenarios("../features/login.feature")


@pytest.fixture
def login_page(browser):
    """共享的login_page fixture"""
    return LoginPage(browser)


# Background步骤
@given("用户打开登录页面")
def open_login_page(login_page):
    """打开登录页面"""
    login_page.open()


# 通用步骤 - 通过参数化处理不同场景
@when(parsers.parse('用户输入用户名 "{username}"'))
def enter_username(login_page, username):
    """输入用户名"""
    login_page.enter_username(username)


@when(parsers.parse('用户输入密码 "{password}"'))
def enter_password(login_page, password):
    """输入密码"""
    login_page.enter_password(password)


@when("用户点击登录按钮")
def click_login_button(login_page):
    """点击登录按钮"""
    login_page.click_login()


# Then步骤 - 成功场景
@then("用户应该看到欢迎消息")
def verify_welcome_message(login_page, take_screenshot):
    """验证欢迎消息"""
    assert login_page.is_displayed(LoginPage.WELCOME_MESSAGE)
    welcome_text = login_page.get_welcome_message()
    assert "欢迎" in welcome_text or "Welcome" in welcome_text
    take_screenshot("login_success")


# Then步骤 - 失败场景
@then(parsers.parse('用户应该看到错误消息 "{error_message}"'))
def verify_error_message(login_page, error_message, take_screenshot):
    """验证错误消息"""
    assert login_page.is_displayed(LoginPage.ERROR_MESSAGE)
    actual_error = login_page.get_error_message()
    assert error_message in actual_error
    take_screenshot("login_failure")
