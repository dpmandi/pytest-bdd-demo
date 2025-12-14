import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from pages.login_page import LoginPage
from pages.search_page import SearchPage
from utils.config import Config


@pytest.fixture(scope="session")
def config():
    """返回配置对象"""
    Config.setup_dirs()
    return Config


@pytest.fixture(scope="function")
def browser(config):
    """初始化浏览器驱动"""
    driver = None

    if config.BROWSER.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if config.HEADLESS:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
    elif config.BROWSER.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        if config.HEADLESS:
            options.add_argument("--headless")
        driver = webdriver.Firefox(
            service=Service(GeckoDriverManager().install()),
            options=options
        )
    elif config.BROWSER.lower() == "edge":
        options = webdriver.EdgeOptions()
        if config.HEADLESS:
            options.add_argument("--headless")
        driver = webdriver.Edge(
            service=Service(EdgeChromiumDriverManager().install()),
            options=options
        )
    else:
        raise ValueError(f"不支持的浏览器: {config.BROWSER}")

    # 设置隐式等待
    driver.implicitly_wait(config.IMPLICIT_WAIT)

    # 最大化窗口
    driver.maximize_window()

    yield driver

    # 测试结束后关闭浏览器
    driver.quit()


@pytest.fixture
def login_page(browser):
    """返回登录页面对象"""
    return LoginPage(browser)


@pytest.fixture
def search_page(browser):
    """返回搜索页面对象"""
    return SearchPage(browser)


@pytest.fixture
def take_screenshot(browser, request):
    """截图fixture"""

    def _take_screenshot(name):
        screenshot_path = Config.SCREENSHOT_DIR / f"{name}_{request.node.name}.png"
        browser.save_screenshot(str(screenshot_path))
        return screenshot_path

    return _take_screenshot


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """生成测试报告时自动截图"""
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' and report.failed:
        # 获取driver并截图
        for fixture_name in item.funcargs:
            if 'browser' in fixture_name:
                browser = item.funcargs[fixture_name]
                try:
                    screenshot = browser.get_screenshot_as_base64()
                    extra.append(pytest_html.extras.image(screenshot, 'Failure Screenshot'))
                except Exception as e:
                    print(f"截图失败: {e}")
        report.extra = extra