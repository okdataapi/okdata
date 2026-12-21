# Company

> 一家企业的工商登记信息：统一社会信用代码、经营状态、类型、法定代表人、注册资本、成立和核准日期、地址和经营范围。

网页版：https://okdata.online/zh/docs/objects/company/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 统一社会信用代码。 |
| `name` | string | 企业名称。 |
| `former_names` | string[] | 曾用名。 |
| `english_name` | string \| null | 英文名（有登记的）。 |
| `status` | string \| null | 经营状态（登记原文）。 |
| `type` | string \| null | 企业类型。 |
| `legal_representative` | string \| null | 法定代表人。 |
| `registered_capital` | string \| null | 注册资本（登记原文）。 |
| `founded_at` | string \| null | 成立日期（ISO）。 |
| `term_end` | string \| null | 营业期限截止；长期为 null。 |
| `approved_at` | string \| null | 核准日期。 |
| `registration_authority` | string \| null | 登记机关。 |
| `registration_number` | string \| null | 注册号。 |
| `organization_code` | string \| null | 组织机构代码。 |
| `tax_number` | string \| null | 纳税人识别号。 |
| `industry` | string \| null | 所属行业。 |
| `province` | string \| null | 省份。 |
| `city` | string \| null | 城市。 |
| `district` | string \| null | 区县。 |
| `address` | string \| null | 注册地址。 |
| `business_scope` | string \| null | 经营范围。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Company 的接口

- [企业工商信息](https://okdata.online/zh/apis/company/get/registration/) (`company.get.registration`): $0.028/次
