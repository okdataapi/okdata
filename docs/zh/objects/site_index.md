# SiteIndex

> 一个域名被百度收录的页面数。

网页版：https://okdata.online/zh/docs/objects/site_index/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `domain` | string | 查询的域名。 |
| `indexed_pages` | integer \| null | 百度收录的页面数。 |
| `checked_at` | string \| null | 查询时间（ISO）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 SiteIndex 的接口

- [百度收录量查询](https://okdata.online/zh/apis/baidu/get/site_index/) (`baidu.get.site_index`): $0.005/次
