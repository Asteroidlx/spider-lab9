# 实践9（实践8）Playwright 综合实践二：元素定位、交互与动态数据抓取

本目录是《大数据采集与处理》实验报告 8 的完整源码与结果（spider_lab9）。

## 文件说明

| 文件 | 内容 |
| --- | --- |
| `task1_locator_practice.py` | 任务1：CSS、XPath、语义化、多元素批量定位（百度首页 `#chat-textarea`） |
| `task2_content_extract.py` | 任务2：`inner_text` / `get_attribute` / `all_text_contents` / `evaluate_all` 三类内容提取 |
| `task3_form_interaction.py` | 任务3：本地表单 `form_demo.html` 的 fill、select_option、check、hover、click |
| `task4_dynamic_scrape.py` | 任务4：无限滚动加载 72 条 + SSR1 电影翻页 10 页 100 条，保存 CSV |
| `form_demo.html` | 任务3 本地测试页 |
| `logs/` | 四个任务的运行日志 |
| `screenshots/form_demo_filled.png` | 任务3 表单提交后的截图 |
| `movies.csv` | 任务4 SSR1 电影数据（100 条） |
| `scroll_products.csv` | 任务4 无限滚动商品（72 条） |

## 运行

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
python task1_locator_practice.py
python task2_content_extract.py
python task3_form_interaction.py
python task4_dynamic_scrape.py
```

环境：Windows 11、Python 3.14.4、Playwright 1.61.0、Chromium 149.0.7827.55。

## 主要结果

- CSS `#chat-textarea` 命中 1（可见）；旧 `#kw` 仍在 DOM 但 `is_visible()=False`；XPath 1、语义化 `get_by_role` 1、批量链接 71；前 5 个链接文本 `['新闻','hao123','地图','贴吧','视频']`。
- 按钮文本“百度一下”、class=`ci-submit-text`、tagName=`BUTTON`；导航 21 条文本、67 条 link；placeholder 为实时热搜。
- 表单：用户名 `zhangsan`、城市 `上海`（value `shanghai`）、复选框 True，结果“欢迎，zhangsan！你选择的城市是：上海，协议已勾选：true”。
- 滚动：`max_rounds=8`，最终去重 72 条；SSR1 翻页 10 页 100 条。
