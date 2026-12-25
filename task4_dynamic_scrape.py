# -*- coding: utf-8 -*-
"""任务4：动态 JS 渲染页面 + 增量爬取 + CSV 保存。

（1）滚动加载：滚动公共练习站，比较滚动前后商品数和页面高度，增量去重；
（2）增量爬取：从 ElementUI 分页的电影站逐页翻页，等首条标题变化后再取下一页，
     用集合去重，保存 movies.csv。
"""
import csv
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
MOVIE_URL = "https://ssr1.scrape.center/"
SCROLL_URL = "https://www.scrapingcourse.com/infinite-scrolling/"


def scrape_scroll_products(page, max_rounds=8):
    """滚动加载：每轮滚到底，读取商品并去重；连续两轮高度不变即终止。"""
    page.goto(SCROLL_URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_selector(".product-item", timeout=30000)
    page.wait_for_timeout(1200)

    seen = {}
    before = page.locator(".product-item").count()
    print("滚动加载初始商品数：", before)
    last_height = page.evaluate("document.body.scrollHeight")
    stable = 0
    for r in range(1, max_rounds + 1):
        page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
        page.wait_for_timeout(1500)
        cards = page.locator(".product-item")
        for i in range(cards.count()):
            c = cards.nth(i)
            name = c.locator(".product-name").inner_text().strip()
            price = c.locator(".product-price").inner_text().strip()
            link = c.locator("a").get_attribute("href") or ""
            seen[name] = (name, price, link)
        new_height = page.evaluate("document.body.scrollHeight")
        print("第%d轮：商品 %d 条，去重后 %d 条，scrollHeight %d -> %d"
              % (r, cards.count(), len(seen), last_height, new_height))
        if new_height == last_height:
            stable += 1
        else:
            stable = 0
        last_height = new_height
        if stable >= 2:
            print("连续两轮高度不变，滚动到底，停止。")
            break
    print("滚动加载停止：共 %d 轮，去重后 %d 条商品" % (r, len(seen)))
    return list(seen.values())


def scrape_movies(page):
    """增量爬取：逐页点击“下一页”，等待首条标题变化，按标题去重。"""
    page.goto(MOVIE_URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_load_state("networkidle")
    page.wait_for_selector(".el-card h2", timeout=20000)
    seen = set()
    movies = []
    page_no = 0
    while True:
        page_no += 1
        cards = page.locator(".el-card")
        n_this = 0
        for i in range(cards.count()):
            c = cards.nth(i)
            title = c.locator("h2").inner_text().strip()
            score = c.locator("p.score").inner_text().strip()
            cats = c.locator("button.category").all_inner_texts()
            gen = "/".join(x.strip() for x in cats)
            info_text = c.locator(".info").first.inner_text().strip()
            parts = [x.strip() for x in info_text.split("/")]
            region = parts[0] if len(parts) > 0 else ""
            duration = parts[1] if len(parts) > 1 else ""
            release = c.locator(".info").nth(1).inner_text().strip()
            if title not in seen:
                seen.add(title)
                movies.append([len(movies) + 1, title, gen, region, duration, release, score])
                n_this += 1
        print("第%d页：卡片 %d 个，新增 %d 条，累计 %d 条" % (page_no, cards.count(), n_this, len(movies)))

        nxt = page.locator(".el-pagination .btn-next")
        if nxt.count() == 0 or not nxt.is_enabled():
            print("下一页按钮不存在或已禁用，停止翻页。")
            break
        first_title = page.locator(".el-card h2").first.inner_text().strip()
        nxt.click()
        page.wait_for_function(
            "prev => document.querySelector('.el-card h2') && "
            "document.querySelector('.el-card h2').innerText.trim() !== prev",
            arg=first_title, timeout=15000)
        time.sleep(0.6)
    return movies


def save_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1366, "height": 900})

        products = scrape_scroll_products(page)
        save_csv(HERE / "scroll_products.csv",
                 ["商品名称", "价格", "链接"], products)
        print("已保存 scroll_products.csv：", len(products), "条")

        movies = scrape_movies(page)
        save_csv(HERE / "movies.csv",
                 ["序号", "书名", "类型", "地区", "时长", "上映日期", "评分"], movies)
        print("已保存 movies.csv：", len(movies), "条")
        print("电影前3条：", movies[:3])
        browser.close()


if __name__ == "__main__":
    main()
