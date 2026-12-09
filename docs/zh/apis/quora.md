# Quora API

> 英文问答社区：问题和回答搜索。

网页版：https://okdata.online/zh/apis/quora/

2 个接口，每次 $0.003。地区：海外。不需要Quora账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Quora 问题搜索](https://okdata.online/zh/apis/quora/questions/search/) | `quora.questions.search` | Post[] | $0.003/次 · 每页约 20 条帖子 |
| [Quora 回答搜索](https://okdata.online/zh/apis/quora/answers/search/) | `quora.answers.search` | Post[] | $0.003/次 · 每页约 20 条帖子 |

## 适合做什么

- 口碑分析: `quora.questions.search`, `quora.answers.search`
- 内容调研: `quora.questions.search`, `quora.answers.search`
