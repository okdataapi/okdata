# XingtuCreatorLinks

> 星图达人连接到的用户：按星图的四个层级，或按用户来自哪类视频。

网页版：https://okdata.online/zh/docs/objects/xingtu_creator_links/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `creator_id` | string | 星图达人 ID。 |
| `type` | string \| null | 星图给达人的连接类型标签，平台原文（传播、种草等）。 |
| `users` | integer \| null | 连接用户总数，星图四个层级合计。 |
| `rank_share` | number \| null | 总数在同类达人中所处的位置，0 到 1（0.05 即前 5%）。 |
| `tiers` | LinkTier[] \| null | 星图把连接用户分成的四层，按星图的编号 1 到 4。 |
| `sources` | LinkSource[] \| null | 连接用户的来源：达人自己的视频（个人）或星图订单视频（星图），各按内容类目分。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### LinkTier

| 字段 | 类型 | 说明 |
|---|---|---|
| `tier` | integer | 层级，1 到 4，按星图的编号。 |
| `users` | integer \| null | 该层的连接用户数。 |
| `share` | number \| null | 该层占全部连接用户的比例，0 到 1。 |
| `industry_median` | integer \| null | 同行业达人这一层的中位数。 |

### LinkSource

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 来源，平台原文：个人是达人自己的视频，星图是星图订单视频。 |
| `users` | integer \| null | 经这一来源连接到的用户数。 |
| `categories` | LinkCategory[] | 他们经由的内容类目，含一级类目和子类目。 |

## 返回 XingtuCreatorLinks 的接口

- [抖音星图达人连接用户](https://okdata.online/zh/apis/douyin/xingtu/creators/links/get/) (`douyin.get.xingtu_creator_links`): $0.045/次
- [抖音星图达人连接用户来源](https://okdata.online/zh/apis/douyin/xingtu/creators/link_sources/get/) (`douyin.get.xingtu_creator_link_sources`): $0.045/次
