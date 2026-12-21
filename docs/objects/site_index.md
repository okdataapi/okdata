# SiteIndex

> How many pages of a domain Baidu has indexed.

Canonical page: https://okdata.online/docs/objects/site_index/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain asked about. |
| `indexed_pages` | integer \| null | Pages of the domain in Baidu's index. |
| `checked_at` | string \| null | When Baidu was asked (ISO). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a SiteIndex

- [Baidu index count for a domain](https://okdata.online/apis/baidu/get/site_index/) (`baidu.get.site_index`): $0.005 per call
