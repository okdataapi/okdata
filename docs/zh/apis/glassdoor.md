# Glassdoor API

> 员工眼中的雇主：企业搜索和资料、员工评价、各职位薪资汇总和在招职位。只有企业数据，不含个人信息。

网页版：https://okdata.online/zh/apis/glassdoor/

5 个接口，每次 $0.0035。地区：海外。不需要Glassdoor账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Glassdoor 企业搜索](https://okdata.online/zh/apis/glassdoor/companies/search/) | `glassdoor.companies.search` | Shop[] | $0.0035/次 · 每页约 10 条结果 |
| [Glassdoor 企业资料](https://okdata.online/zh/apis/glassdoor/companies/get/) | `glassdoor.companies.get` | Shop | $0.0035/次 |
| [Glassdoor 员工评价](https://okdata.online/zh/apis/glassdoor/companies/reviews/list/) | `glassdoor.companies.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Glassdoor 各职位薪资](https://okdata.online/zh/apis/glassdoor/companies/salaries/list/) | `glassdoor.companies.salaries.list` | Job[] | $0.0035/次 · 每页约 20 条结果 |
| [Glassdoor 企业在招职位](https://okdata.online/zh/apis/glassdoor/companies/jobs/list/) | `glassdoor.companies.jobs.list` | Job[] | $0.0035/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `glassdoor.companies.search`, `glassdoor.companies.get`, `glassdoor.companies.reviews.list`, `glassdoor.companies.salaries.list`, `glassdoor.companies.jobs.list`
- 口碑分析: `glassdoor.companies.search`, `glassdoor.companies.reviews.list`
