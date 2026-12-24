# McnAgency

> 抖音星图上的一家 MCN 机构：签约达人数、达人粉丝总数、星图给它的评分和星级、擅长的内容类目、机构自我介绍，以及三位头部达人。

网页版：https://okdata.online/zh/docs/objects/mcn_agency/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 星图里这家机构的 ID。 |
| `name` | string | 机构名称。 |
| `logo_url` | string \| null | 机构 logo。 |
| `description` | string \| null | 机构在星图上的自我介绍，不含联系方式：句子里出现电话、微信号、邮箱、链接、街道地址或机构负责人的，从那一小句起去掉。 |
| `creators` | integer \| null | 在星图签约的达人数。 |
| `followers` | integer \| null | 这些达人的抖音粉丝数之和。 |
| `score` | number \| null | 星图给机构的综合评分（越高越好）。 |
| `growth_score` | number \| null | 星图给机构的成长评分（越高越好）。 |
| `stars` | integer \| null | 星图给机构的星级：0（无星）到 3（三星）。 |
| `categories` | string[] \| null | 机构擅长的内容类目（星图的类目名）。 |
| `top_creators` | McnCreator[] | 最多三位头部达人；星图没有列出时为空。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### McnCreator

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 达人的星图 ID，可传给 douyin.get.xingtu_creator。 |
| `name` | string \| null | 达人昵称。 |

## 返回 McnAgency 的接口

- [抖音星图 MCN 机构](https://okdata.online/zh/apis/douyin/xingtu/mcns/search/) (`douyin.search.xingtu_mcns`): $0.012/次 · 每页约 20 条结果
