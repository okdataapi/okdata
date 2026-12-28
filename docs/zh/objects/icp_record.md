# IcpRecord

> 网站或 App 的 ICP 备案：备案号、网站或 App 名称、主办单位及性质、审核时间。

网页版：https://okdata.online/zh/docs/objects/icp_record/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `domain` | string | 查询的域名；App 的备案为空（包名在 ext 里）。 |
| `icp_number` | string \| null | 备案号。 |
| `site_name` | string \| null | 网站或 App 名称。 |
| `owner` | string \| null | 主办单位名称。 |
| `owner_type` | string \| null | 主办单位性质：企业、个人、事业单位等。 |
| `approved_at` | string \| null | 审核通过时间（ISO）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 IcpRecord 的接口

- [网站 ICP 备案查询](https://okdata.online/zh/apis/company/get/icp/) (`company.get.icp`): $0.016/次
- [企业 App 备案查询](https://okdata.online/zh/apis/company/app_filings/list/) (`company.list.app_filings`): $0.028/次 · 每页约 20 条结果
