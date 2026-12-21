# IcpRecord

> A website's ICP filing in China: the filing number, site name, who filed it and when it was approved.

Canonical page: https://okdata.online/docs/objects/icp_record/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain asked about. |
| `icp_number` | string \| null | The filing number. |
| `site_name` | string \| null | Site name as filed. |
| `owner` | string \| null | Who filed it, as the registry shows it. |
| `owner_type` | string \| null | Owner type: 企业, 个人, 事业单位… |
| `approved_at` | string \| null | When the filing was approved (ISO). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a IcpRecord

- [Website ICP filing](https://okdata.online/apis/company/get/icp/) (`company.get.icp`): $0.016 per call
