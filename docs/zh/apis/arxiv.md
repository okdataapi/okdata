# arXiv API

> 学术论文预印本平台：论文搜索、论文详情（摘要、作者和学科分类）和学科分类下的最新论文。

网页版：https://okdata.online/zh/apis/arxiv/

3 个接口，每次 $0.0025 到 $0.045。地区：海外。不需要arXiv账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [arXiv 论文搜索](https://okdata.online/zh/apis/arxiv/papers/search/) | `arxiv.search.papers` | Post[] | $0.045/次 · 每页约 20 条帖子 |
| [arXiv 论文详情](https://okdata.online/zh/apis/arxiv/papers/get/) | `arxiv.get.paper` | Post | $0.0025/次 |
| [arXiv 学科分类最新论文](https://okdata.online/zh/apis/arxiv/categories/papers/list/) | `arxiv.list.category_papers` | Post[] | $0.045/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `arxiv.search.papers`, `arxiv.get.paper`, `arxiv.list.category_papers`
- 热点研究: `arxiv.search.papers`, `arxiv.list.category_papers`
