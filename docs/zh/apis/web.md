# 网页 API

> 任意公开网页，按链接现读：正文转成干净的 Markdown（适合 AI 模型和检索索引），或网站返回的 HTML。

网页版：https://okdata.online/zh/apis/web/

4 个接口，每次 $0.005。地区：海外。不需要网页账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [网页转 Markdown](https://okdata.online/zh/apis/web/pages/markdown/get/) | `web.get.page_markdown` | Post | $0.005/次 |
| [网页 HTML 源码](https://okdata.online/zh/apis/web/pages/html/get/) | `web.get.page_html` | Post | $0.005/次 |
| [批量网页转 Markdown](https://okdata.online/zh/apis/web/pages/list/) | `web.list.pages` | Post[] | $0.005/次 · 每页约 20 条帖子 |
| [整站网页转 Markdown](https://okdata.online/zh/apis/web/sites/pages/list/) | `web.list.site_pages` | Post[] | $0.005/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `web.get.page_markdown`, `web.get.page_html`, `web.list.pages`, `web.list.site_pages`
