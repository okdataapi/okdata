# 番茄小说 API

> 字节跳动的免费网文平台：男频女频分类榜单、榜单分类和小说详情。

网页版：https://okdata.online/zh/apis/fanqie/

3 个接口，每次 $0.007 到 $0.06。地区：中国大陆。不需要番茄小说账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [番茄小说榜单](https://okdata.online/zh/apis/fanqie/books/trending/) | `fanqie.trending.books` | MediaTitle[] | $0.06/次 · 每页约 20 条结果 |
| [番茄小说榜单分类](https://okdata.online/zh/apis/fanqie/categories/list/) | `fanqie.list.categories` | SearchFilter[] | $0.007/次 · 每页约 40 条结果 |
| [番茄小说详情](https://okdata.online/zh/apis/fanqie/books/get/) | `fanqie.get.book` | MediaTitle | $0.035/次 |

## 适合做什么

- 热点研究: `fanqie.trending.books`, `fanqie.list.categories`
- 内容调研: `fanqie.trending.books`, `fanqie.get.book`
- 竞品监控: `fanqie.get.book`
