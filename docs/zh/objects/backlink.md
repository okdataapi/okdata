# Backlink

> 另一个页面指向某网站或页面的一条链接：它所在的页面、指向的页面、链接文字、搜索引擎是否跟随、首次和最后一次看到的时间，以及权重估算。

网页版：https://okdata.online/zh/docs/objects/backlink/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `source_url` | string | 链接所在的页面。 |
| `source_domain` | string \| null | 该页面的域名。 |
| `source_title` | string \| null | 该页面的标题。 |
| `target_url` | string \| null | 它指向的页面（所查网站上的）。 |
| `anchor` | string \| null | 链接文字；图片链接为图片的 alt 文本；没有时为 null。 |
| `type` | string \| null | 链接类型：anchor（文字链接）、image（图片）、redirect（跳转）、canonical 或 alternate。 |
| `dofollow` | boolean \| null | 搜索引擎是否跟随：没有标 nofollow 即为 true。 |
| `first_seen` | string \| null | 首次发现这条链接的时间（ISO）。 |
| `last_seen` | string \| null | 最后一次看到它的时间（ISO）。 |
| `lost` | boolean \| null | 最后一次检查时已不在。 |
| `rank` | integer \| null | 这条链接的权重估算，0 到 100。 |
| `domain_rank` | integer \| null | 链接所在域名的权重估算，0 到 100。 |
| `spam_score` | integer \| null | 这条链接的垃圾度估算，0 到 100。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Backlink 的接口

- [网站外链明细](https://okdata.online/zh/apis/seo/backlinks/list/) (`seo.list.backlinks`): $0.095/次 · 每页约 100 条结果
