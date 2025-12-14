## Run from cli
```commandline
# 安装依赖
pip install -r requirements.txt

# 运行所有测试
pytest

# 运行特定feature
pytest tests/test_login.py -v

# 运行带标签的测试
pytest -m smoke

# 生成Allure报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results

# 并行运行测试
pytest -n auto
```