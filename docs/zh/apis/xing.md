# XING API

> 德语区职业社交网络，只含职位和公司：按关键词和城市搜职位（含薪资范围）、单个职位的完整描述，以及公司主页（规模、行业、关注人数和 kununu 评分）。不提供个人资料。

网页版：https://okdata.online/zh/apis/xing/

3 个接口，每次 $0.0035。地区：海外。不需要XING账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [XING 职位搜索](https://okdata.online/zh/apis/xing/jobs/search/) | `xing.search.jobs` | Job[] | $0.0035/次 · 每页约 20 条结果 |
| [XING 职位详情](https://okdata.online/zh/apis/xing/jobs/get/) | `xing.get.job` | Job | $0.0035/次 |
| [XING 公司主页](https://okdata.online/zh/apis/xing/companies/get/) | `xing.get.company` | Account | $0.0035/次 |

## 适合做什么

- 竞品监控: `xing.search.jobs`, `xing.get.job`, `xing.get.company`
- 热点研究: `xing.search.jobs`
