# Snippet

> 一段短文本，带标题、出处和对应日期：比如新闻简报里的一条、一条热评。

网页版：https://okdata.online/zh/docs/objects/snippet/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer \| null | 在列表里的位置，从 1 开始；单条文本为 null。 |
| `title` | string \| null | 标题（有的话）。 |
| `text` | string | 正文。 |
| `source` | string \| null | 文本的出处，按来源的写法：比如热评所在的歌曲。 |
| `date` | string \| null | 文本对应的日期，YYYY-MM-DD（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Snippet 的接口

- [每日简报](https://okdata.online/zh/apis/news/briefs/list/) (`news.list.daily_briefs`): $0.0025/次 · 每页约 40 条结果
- [网易云音乐随机热评](https://okdata.online/zh/apis/netease_music/hot_comments/random/) (`netease_music.get.random_hot_comment`): $0.0025/次
- [转转机型验机记录](https://okdata.online/zh/apis/zhuanzhuan/models/inspections/list/) (`zhuanzhuan.list.model_inspections`): $0.06/次 · 每页约 40 条结果
- [转转回收瑕疵影响榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/defects/list/) (`zhuanzhuan.list.trade_in_defects`): $0.06/次 · 每页约 8 条结果
- [网易云音乐歌曲百科](https://okdata.online/zh/apis/netease_music/songs/facts/list/) (`netease_music.list.song_facts`): $0.035/次 · 每页约 12 条结果
