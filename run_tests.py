#!/usr/bin/env python3
import subprocess
import sys
import os


def run_tests():
    """运行测试的脚本"""
    test_cases = [
        ["pytest", "tests/test_login.py", "-v", "--html=reports/login_report.html"],
        ["pytest", "tests/test_search.py", "-v", "--html=reports/search_report.html"],
    ]

    for cmd in test_cases:
        print(f"\n运行命令: {' '.join(cmd)}")
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print(f"测试失败: {cmd}")
            sys.exit(result.returncode)

    print("\n所有测试完成!")


if __name__ == "__main__":
    # 确保报告目录存在
    os.makedirs("reports", exist_ok=True)
    run_tests()