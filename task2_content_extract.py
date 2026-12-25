# -*- coding: utf-8 -*-
"""任务2：内容提取专项练习（百度首页）。

练习文本提取 inner_text、属性提取 get_attribute、批量提取 all_text_contents
与 evaluate_all 三类内容提取方法。
"""
from playwright.sync_api import sync_playwright

URL = "https://www.baidu.com/"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("#chat-textarea", timeout=20000)

        btn = page.get_by_role("button", name="百度一下")
        print("按钮文本：", btn.inner_text())
        print("placeholder：", page.locator("#chat-textarea").get_attribute("placeholder"))
        print("导航文本：", page.locator("#s-top-left a").all_text_contents())
        hrefs = page.locator("a[href]").evaluate_all("els => els.map(e => e.href)")
        print("链接数量：", len(hrefs), "前3 个：", hrefs[:3])
        print("按钮 tagName / class：",
              btn.evaluate("e => e.tagName + ' | ' + e.className"))
        browser.close()


if __name__ == "__main__":
    main()
