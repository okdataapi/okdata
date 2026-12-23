# TrafficRestriction

> 中国某城市某天的机动车尾号限行：当天是否限行、限行尾号、时段、区域和规则原文。

网页版：https://okdata.online/zh/docs/objects/traffic_restriction/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `city` | string | 城市名称。 |
| `city_code` | string | 城市的 6 位行政区划代码。 |
| `date` | string | 日期，YYYY-MM-DD，北京时间。 |
| `weekday` | string \| null | 星期几（星期二）。 |
| `vehicle_type` | string \| null | 规则针对哪类车，按城市的写法（通用表示所有车）。 |
| `restricted` | boolean \| null | 当天是否按尾号限行；城市写「不限行」时为 false。 |
| `plates` | string \| null | 当天限行的尾号，按城市的写法（1和6）；不限行时为 null。 |
| `plate_rule` | string \| null | 按车牌哪一位算，按城市的写法。 |
| `hours` | string[] \| null | 限行时段，按城市给出的写法（07:00-20:00）；城市给了名称的，名称写在前面。 |
| `zone` | string \| null | 限行区域，按城市的写法。 |
| `rule` | string \| null | 规则原文。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 TrafficRestriction 的接口

- [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/) (`all.list.traffic_restrictions`): $0.007/次 · 每页约 10 条结果
