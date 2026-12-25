# -*- coding: utf-8 -*-
"""任务1：Locator 定位器专项练习（百度首页）。

分别用 CSS 选择器、XPath、语义化定位、多元素批量定位四种方式定位页面元素，
并用 count() 验证命中数量。
"""
from playwright.sync_api import sync_playwright

URL = "https://www.baidu.com/"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("#chat-textarea", timeout=20000)

        # 百度首页改版后旧搜索框 #kw 仍在 DOM 中但已被隐藏，当前可见搜索框是 #chat-textarea
        old_kw = page.locator("#kw")
        print("旧选择器 #kw 的 count：", old_kw.count(), "是否可见：", old_kw.is_visible())
        kw_css = page.locator("#chat-textarea")
        print("CSS 命中：", kw_css.count(), "是否可见：", kw_css.is_visible())
        kw_xpath = page.locator("xpath=//*[@id='chat-textarea']")
        print("XPath 命中：", kw_xpath.count())
        btn = page.get_by_role("button", name="百度一下")
        print("语义化命中：", btn.count())
        links = page.locator("a")
        print("批量命中：", links.count())
        print("前5 个文本：", links.all_text_contents()[:5])
        print("定位器可用性检查（count>0 且唯一）：",
              kw_css.count() == 1 and kw_xpath.count() == 1 and btn.count() == 1)
        browser.close()


if __name__ == "__main__":
    main()
