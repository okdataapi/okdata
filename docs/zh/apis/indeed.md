# Indeed API

> 全球最大的招聘网站：带薪资的职位搜索，以及员工对企业的评分。只有企业数据，不含个人信息。

网页版：https://okdata.online/zh/apis/indeed/

3 个接口，每次 $0.003。地区：海外。不需要Indeed账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Indeed 职位搜索](https://okdata.online/zh/apis/indeed/jobs/search/) | `indeed.jobs.search` | Job[] | $0.003/次 · 每页约 15 条结果 |
| [Indeed 雇主评价](https://okdata.online/zh/apis/indeed/companies/reviews/list/) | `indeed.companies.reviews.list` | Review[] | $0.003/次 · 每页约 20 条评价 |
| [Indeed 各职位薪资](https://okdata.online/zh/apis/indeed/companies/salaries/list/) | `indeed.companies.salaries.list` | Job[] | $0.003/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `indeed.jobs.search`, `indeed.companies.reviews.list`, `indeed.companies.salaries.list`
- 热点研究: `indeed.jobs.search`
- 口碑分析: `indeed.companies.reviews.list`
