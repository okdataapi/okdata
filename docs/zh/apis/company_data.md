# 全球企业数据 API

> 全球公司：按域名查企业概况、按一句描述找公司、按名称查品牌，以及一家公司的同行和竞争对手。只有公司层面的数据。

网页版：https://okdata.online/zh/apis/company_data/

4 个接口，每次 $0.0025 到 $0.045。地区：海外。不需要全球企业数据账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [按域名查企业概况](https://okdata.online/zh/apis/company_data/companies/get/) | `company_data.get.company` | CompanyProfile | $0.022/次 |
| [按描述搜公司](https://okdata.online/zh/apis/company_data/companies/search/) | `company_data.search.companies` | CompanyProfile[] | $0.007/次 · 每页约 10 条结果 |
| [公司的同行与竞争对手](https://okdata.online/zh/apis/company_data/companies/related/) | `company_data.related.companies` | CompanyProfile[] | $0.045/次 · 每页约 10 条结果 |
| [品牌检索](https://okdata.online/zh/apis/company_data/brands/search/) | `company_data.search.brands` | CompanyProfile[] | $0.0025/次 · 每页约 10 条结果 |

## 适合做什么

- 竞品监控: `company_data.get.company`, `company_data.search.companies`, `company_data.related.companies`, `company_data.search.brands`
- 选品定价: `company_data.get.company`, `company_data.search.companies`, `company_data.search.brands`
