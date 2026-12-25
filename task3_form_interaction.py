# -*- coding: utf-8 -*-
"""任务3：页面交互操作练习（本地 form_demo.html）。

依次执行：输入文本 → 下拉选择 → 复选框勾选 → 悬停 → 点击提交 → 读取结果。
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
FORM_PAGE = HERE / "form_demo.html"
SHOT = HERE / "screenshots" / "form_demo_filled.png"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1000, "height": 760})
        page.goto(FORM_PAGE.as_uri(), wait_until="domcontentloaded")

        page.locator("#username").fill("zhangsan")
        print("输入框值：", page.locator("#username").input_value())

        page.locator("#city").select_option(label="上海")
        print("下拉选中值：", page.locator("#city").input_value())
        print("下拉选中文本：", page.locator("#city option:checked").inner_text())

        page.locator("#agreement").check()
        print("复选框状态：", page.locator("#agreement").is_checked())

        page.locator("#submit").hover()
        page.locator("#submit").click()
        page.wait_for_selector("#result")
        print("提交结果：", page.locator("#result").inner_text())

        SHOT.parent.mkdir(exist_ok=True)
        page.screenshot(path=str(SHOT), full_page=True)
        print("页面截图：", SHOT.name)
        browser.close()


if __name__ == "__main__":
    main()
