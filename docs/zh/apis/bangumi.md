# Bangumi 番组计划 API

> ACG 作品数据库：条目搜索和详情，带 10 分制评分、站内排名和想看、在看、看过人数。

网页版：https://okdata.online/zh/apis/bangumi/

2 个接口，每次 $0.035 到 $0.06。地区：中国大陆。不需要Bangumi 番组计划账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Bangumi 条目搜索](https://okdata.online/zh/apis/bangumi/subjects/search/) | `bangumi.search.subjects` | MediaTitle[] | $0.06/次 · 每页约 20 条结果 |
| [Bangumi 条目详情](https://okdata.online/zh/apis/bangumi/subjects/get/) | `bangumi.get.subject` | MediaTitle | $0.035/次 |

## 适合做什么

- 内容调研: `bangumi.search.subjects`, `bangumi.get.subject`
- 口碑分析: `bangumi.search.subjects`
