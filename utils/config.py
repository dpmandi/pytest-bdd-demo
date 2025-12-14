import os
from pathlib import Path


class Config:
    # 项目根目录
    BASE_DIR = Path(__file__).parent.parent

    # 测试配置
    BROWSER = "chrome"  # chrome, firefox, edge
    HEADLESS = False
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15

    # 测试数据
    TEST_URL = "https://example.com"

    # 报告配置
    REPORT_DIR = BASE_DIR / "reports"
    SCREENSHOT_DIR = REPORT_DIR / "screenshots"

    @classmethod
    def setup_dirs(cls):
        """创建必要的目录"""
        cls.SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)