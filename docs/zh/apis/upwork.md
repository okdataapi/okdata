# Upwork API

> 海外自由职业外包平台：公开项目需求，带预算或时薪范围、技能、投标数和雇主的匿名雇佣记录。

网页版：https://okdata.online/zh/apis/upwork/

2 个接口，每次 $0.0025 到 $0.0035。地区：海外。不需要Upwork账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Upwork 项目详情](https://okdata.online/zh/apis/upwork/jobs/get/) | `upwork.get.job` | Job | $0.0025/次 |
| [Upwork 职位搜索](https://okdata.online/zh/apis/upwork/jobs/search/) | `upwork.search.jobs` | Job[] | $0.0035/次 · 每页约 20 条结果 |

## 适合做什么

- 选品定价: `upwork.get.job`, `upwork.search.jobs`
- 热点研究: `upwork.search.jobs`
