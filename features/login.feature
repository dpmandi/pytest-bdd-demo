# features/login.feature
Feature: 用户登录功能
  作为网站用户
  我想要登录到系统
  以便访问我的个人账户

  Background:
    给定 用户打开登录页面

  Scenario: 使用有效凭据登录成功
    当 用户输入用户名 "testuser"
    并且 用户输入密码 "testpass123"
    并且 用户点击登录按钮
    那么 用户应该看到欢迎消息

  Scenario: 使用无效密码登录失败
    当 用户输入用户名 "testuser"
    并且 用户输入密码 "wrongpass"
    并且 用户点击登录按钮
    那么 用户应该看到错误消息 "密码错误"