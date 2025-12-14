from selenium.webdriver.common.by import By
from .base_page import BasePage


class SearchPage(BasePage):
    # 定位器
    SEARCH_INPUT = (By.ID, "searchInput")
    SEARCH_BUTTON = (By.ID, "searchButton")
    SEARCH_RESULTS = (By.CLASS_NAME, "search-result")
    NO_RESULTS_MESSAGE = (By.CLASS_NAME, "no-results")

    def __init__(self, driver):
        super().__init__(driver)

    def search_product(self, keyword):
        """搜索商品"""
        self.enter_search_keyword(keyword)
        self.click_search()

    def enter_search_keyword(self, keyword):
        """输入搜索关键词"""
        self.send_keys(self.SEARCH_INPUT, keyword)

    def click_search(self):
        """点击搜索按钮"""
        self.click(self.SEARCH_BUTTON)

    def get_search_results(self):
        """获取搜索结果列表"""
        return self.find_elements(self.SEARCH_RESULTS)

    def get_no_results_message(self):
        """获取无结果提示信息"""
        return self.get_text(self.NO_RESULTS_MESSAGE)