# 企业工商 API

> 企业工商登记（按名称或统一社会信用代码查）、网站 ICP 备案和企业名下 App 的备案。

网页版：https://okdata.online/zh/apis/company/

3 个接口，每次 $0.016 到 $0.028。地区：中国大陆。不需要企业工商账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [企业工商信息](https://okdata.online/zh/apis/company/get/registration/) | `company.get.registration` | Company | $0.028/次 |
| [网站 ICP 备案查询](https://okdata.online/zh/apis/company/get/icp/) | `company.get.icp` | IcpRecord | $0.016/次 |
| [企业 App 备案查询](https://okdata.online/zh/apis/company/app_filings/list/) | `company.list.app_filings` | IcpRecord[] | $0.028/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `company.get.registration`, `company.get.icp`, `company.list.app_filings`
