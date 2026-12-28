# RegionInterest

> Google Trends 上一个国家的某个地区（州、省或都道府县）以及每个关键词在这里的数值：查一个词时是热度，0 到 100，以热度最高的地区为 100；查几个词时是每个词在这几个词的搜索里所占的比例。

网页版：https://okdata.online/zh/docs/objects/region_interest/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `code` | string \| null | Google Trends 给该地区的代码：ISO 3166-2，如 US-CA、JP-13。 |
| `name` | string | 地区名称（英文）。 |
| `rank` | integer | 在 Google Trends 列表里的名次，从 1 开始。 |
| `keywords` | RegionKeyword[] | 每个关键词在该地区的数值，按传入顺序。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### RegionKeyword

| 字段 | 类型 | 说明 |
|---|---|---|
| `keyword` | string | 关键词。 |
| `value` | number \| null | 只查一个词时：它在该地区的热度，0 到 100，100 为热度最高的地区。查几个词时：它在该地区这几个词的搜索里所占的百分比。Google Trends 数据太少时为 null。 |

## 返回 RegionInterest 的接口

- [Google Trends 分地区搜索热度](https://okdata.online/zh/apis/google/trends/interest/regions/list/) (`google.list.search_interest_regions`): $0.007/次 · 每页约 50 条结果
