# Company

> A Chinese company as the business registry lists it: credit code, status, type, legal representative, capital, dates, address and business scope.

Canonical page: https://okdata.online/docs/objects/company/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The unified social credit code (统一社会信用代码). |
| `name` | string | The registered name. |
| `former_names` | string[] | Names it was registered under before. |
| `english_name` | string \| null | English name, where registered. |
| `status` | string \| null | Registration status, in Chinese as the registry gives it. |
| `type` | string \| null | Company type, in Chinese. |
| `legal_representative` | string \| null | The legal representative (法定代表人). |
| `registered_capital` | string \| null | Registered capital as the registry writes it. |
| `founded_at` | string \| null | Date founded (ISO). |
| `term_end` | string \| null | End of the business term; null when open-ended. |
| `approved_at` | string \| null | Date of the last approval (核准日期). |
| `registration_authority` | string \| null | The registering authority. |
| `registration_number` | string \| null | Registration number (注册号). |
| `organization_code` | string \| null | Organization code (组织机构代码). |
| `tax_number` | string \| null | Taxpayer number. |
| `industry` | string \| null | Industry, in Chinese. |
| `province` | string \| null | Province. |
| `city` | string \| null | City. |
| `district` | string \| null | District. |
| `address` | string \| null | Registered address. |
| `business_scope` | string \| null | Business scope as registered. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Company

- [Chinese company registration](https://okdata.online/apis/company/get/registration/) (`company.get.registration`): $0.028 per call
