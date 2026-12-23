# KeywordRank

> 商店搜索里的一个关键词：月搜索量、结果数，以及所查商品或 App 在搜索结果里排第几。

网页版：https://okdata.online/zh/docs/objects/keyword_rank/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `keyword` | string | 关键词，即用户输入的搜索词。 |
| `search_volume` | integer \| null | 在商店里每月的搜索量估算；搜索太少、无法估算时为 0。 |
| `results` | integer \| null | 商店对这个词显示的结果数（有给出时）。 |
| `ranked_at` | string \| null | 看到这些位置的时间（ISO 8601，UTC）。 |
| `rankings` | KeywordPosition[] | 所查的每个商品或 App 在搜索结果里的位置，按所查的顺序。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### KeywordPosition

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 商品或 App 的 ID：亚马逊是 ASIN，App Store 和 Google Play 是 App 的 ID。 |
| `position` | integer \| null | 它在搜索结果里的位置，从 1 开始。 |
| `placement` | string \| null | 它在那里是广告（sponsored）还是自然结果（organic）。 |

## 返回 KeywordRank 的接口

- [亚马逊商品排名关键词](https://okdata.online/zh/apis/amazon/products/keywords/list/) (`amazon.list.ranked_keywords`): $0.60/次 · 每页约 20 条结果
- [亚马逊多个商品的共同关键词](https://okdata.online/zh/apis/amazon/keywords/intersections/list/) (`amazon.list.keyword_intersections`): $0.028/次 · 每页约 100 条结果
