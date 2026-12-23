# LinkProfile

> 某个网站或页面、它的某个页面、某个引用域名、某段锚文本、某个竞争域名或某个月的外链数字：外链数、引用域名数和引用页面数，以及权重和垃圾度估算。

网页版：https://okdata.online/zh/docs/objects/link_profile/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `target` | string | 这组数字对应的对象：所查的网站或页面、它的某个页面、某个引用域名、某段锚文本（没有文字的链接为 ""）或某个竞争域名。 |
| `date` | string \| null | 按月历史里为该月最后一天（YYYY-MM-DD）；其他情况为 null。 |
| `backlinks` | integer \| null | 指向它的外链数。 |
| `referring_domains` | integer \| null | 链接到它的域名数。 |
| `referring_pages` | integer \| null | 链接到它的页面数。 |
| `broken_backlinks` | integer \| null | 指向已失效页面的外链数。 |
| `rank` | integer \| null | 权重估算，0 到 100。 |
| `spam_score` | integer \| null | 外链的垃圾度估算，0 到 100。 |
| `first_seen` | string \| null | 首次发现指向它的链接的时间（ISO）。 |
| `lost_at` | string \| null | 链接全部消失时为最后一次看到的时间（ISO）；仍有链接时为 null。 |
| `new_backlinks` | integer \| null | 按月历史里为当月新增的外链数；其他情况为 null。 |
| `lost_backlinks` | integer \| null | 按月历史里为当月丢失的外链数；其他情况为 null。 |
| `new_referring_domains` | integer \| null | 按月历史里为当月新增的引用域名数；其他情况为 null。 |
| `lost_referring_domains` | integer \| null | 按月历史里为当月丢失的引用域名数；其他情况为 null。 |
| `shared_referring_domains` | integer \| null | 竞争域名与所查网站共有的引用域名数；其他情况为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 LinkProfile 的接口

- [网站外链概况](https://okdata.online/zh/apis/seo/backlinks/summary/get/) (`seo.get.backlink_summary`): $0.095/次
- [外链逐月历史](https://okdata.online/zh/apis/seo/backlinks/history/) (`seo.history.backlinks`): $0.12/次 · 每页约 100 条结果
- [链接到网站的域名](https://okdata.online/zh/apis/seo/backlinks/referring_domains/list/) (`seo.list.referring_domains`): $0.095/次 · 每页约 100 条结果
- [外链锚文本](https://okdata.online/zh/apis/seo/backlinks/anchors/list/) (`seo.list.backlink_anchors`): $0.095/次 · 每页约 100 条结果
- [网站外链最多的页面](https://okdata.online/zh/apis/seo/backlinks/pages/list/) (`seo.list.top_linked_pages`): $0.095/次 · 每页约 100 条结果
- [外链竞争对手](https://okdata.online/zh/apis/seo/backlinks/competitors/list/) (`seo.list.backlink_competitors`): $0.095/次 · 每页约 100 条结果
- [批量查外链数](https://okdata.online/zh/apis/seo/backlinks/counts/list/) (`seo.list.backlink_counts`): $0.24/次 · 每页约 1000 条结果
