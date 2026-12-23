# CompanyProfile

> 一家公司：做什么、所属行业、规模、成立年份、总部、融资，以及它在其他网站上的主页。

网页版：https://okdata.online/zh/docs/objects/company_profile/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 传给该平台其他接口的值：公司的域名。 |
| `rank` | integer \| null | 在榜单或列表里的位置，从 1 开始；按代码查询时为 null。 |
| `name` | string | 公司或品牌名称。 |
| `domain` | string \| null | 公司官网的域名。 |
| `description` | string \| null | 公司简介：做什么，用公司自己的说法。 |
| `industry` | string \| null | 所属行业，用来源的叫法。 |
| `type` | string \| null | 公司类型：private（私营）、public（上市）等，用来源的说法。 |
| `employees` | integer \| null | 员工人数（有的话）。 |
| `size` | string \| null | 员工规模区间，用来源的写法，如 1001-5000。 |
| `founded` | integer \| null | 成立年份。 |
| `country` | string \| null | 总部所在国家，两位代码（US、IE 等）。 |
| `city` | string \| null | 总部所在城市。 |
| `address` | string \| null | 总部街道地址（有的话）。 |
| `logo_url` | string \| null | 公司 logo 的链接（有的话）。 |
| `links` | object \| null | 公司在其他网站上的官方主页，按网站：linkedin、x、facebook、instagram、youtube、github、crunchbase 等。 |
| `funding_usd` | number \| null | 累计融资额，美元（已知的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 CompanyProfile 的接口

- [按域名查企业概况](https://okdata.online/zh/apis/company_data/companies/get/) (`company_data.get.company`): $0.022/次
- [按描述搜公司](https://okdata.online/zh/apis/company_data/companies/search/) (`company_data.search.companies`): $0.007/次 · 每页约 10 条结果
- [公司的同行与竞争对手](https://okdata.online/zh/apis/company_data/companies/related/) (`company_data.related.companies`): $0.045/次 · 每页约 10 条结果
- [品牌检索](https://okdata.online/zh/apis/company_data/brands/search/) (`company_data.search.brands`): $0.0025/次 · 每页约 10 条结果
