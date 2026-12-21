# Trustpilot API

> 客户如何评价一家企业（按网站域名）：TrustScore、各星级分布和评论正文。

网页版：https://okdata.online/zh/apis/trustpilot/

2 个接口，每次 $0.0035。地区：海外。不需要Trustpilot账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Trustpilot 企业评分](https://okdata.online/zh/apis/trustpilot/companies/get/) | `trustpilot.companies.get` | Shop | $0.0035/次 |
| [Trustpilot 评论](https://okdata.online/zh/apis/trustpilot/companies/reviews/list/) | `trustpilot.companies.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |

## 适合做什么

- 口碑分析: `trustpilot.companies.get`, `trustpilot.companies.reviews.list`
- 竞品监控: `trustpilot.companies.get`, `trustpilot.companies.reviews.list`
