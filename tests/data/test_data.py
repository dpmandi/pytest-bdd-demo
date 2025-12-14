# tests/data/test_data.py
import json
from dataclasses import dataclass
from typing import List


@dataclass
class User:
    username: str
    password: str
    expected_result: str


class TestData:
    @staticmethod
    def load_users_from_json(file_path: str) -> List[User]:
        """从JSON文件加载测试用户数据"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        return [
            User(
                username=item['username'],
                password=item['password'],
                expected_result=item['expected_result']
            )
            for item in data['users']
        ]

    @staticmethod
    def get_login_test_data():
        """获取登录测试数据"""
        return [
            ("admin", "admin123", "success"),
            ("testuser", "wrongpass", "failure"),
            ("", "password", "failure"),
        ]