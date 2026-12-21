# BoxOffice

> 一部电影某一天的票房：当日票房和占比、排片场次、上座率和累计票房，来自单日票房榜或影片的逐日票房。

网页版：https://okdata.online/zh/docs/objects/box_office/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `movie_id` | string | 影片在平台上的 ID，影片相关接口直接用它。 |
| `title` | string | 片名。 |
| `date` | string | 日期，YYYY-MM-DD，北京时间。 |
| `rank` | integer \| null | 在当天票房榜上的名次，从 1 开始；影片逐日票房里为 null。 |
| `box_office` | number \| null | 当日票房，单位是货币单位（元）；今天的是截至目前的票房。 |
| `currency` | string \| null | ISO 货币代码。 |
| `box_office_share` | number \| null | 占当日全部影片票房的比例，百分数（28.8 即 28.8%）。 |
| `shows` | integer \| null | 当日排片场次。 |
| `show_share` | number \| null | 排片占比，百分数。 |
| `occupancy` | number \| null | 上座率，百分数。 |
| `total_box_office` | number \| null | 上映以来的累计票房，单位是货币单位，按平台显示的取整。 |
| `days_released` | integer \| null | 上映天数，上映首日为 1。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 BoxOffice 的接口

- [猫眼单日票房榜](https://okdata.online/zh/apis/maoyan/box_office/daily/list/) (`maoyan.list.daily_box_office`): $0.24/次 · 每页约 155 条结果
- [猫眼实时票房](https://okdata.online/zh/apis/maoyan/box_office/realtime/list/) (`maoyan.list.realtime_box_office`): $0.15/次 · 每页约 102 条结果
- [猫眼影片逐日票房](https://okdata.online/zh/apis/maoyan/box_office/movies/history/) (`maoyan.history.movie_box_office`): $0.06/次 · 每页约 30 条结果
