# ChannelsCollection

> 视频号账号的一个合集。

网页版：https://okdata.online/zh/docs/objects/channels_collection/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 合集 ID，可原样传给取合集视频的接口。 |
| `name` | string | 合集名称。 |
| `description` | string \| null | 合集简介；没有时为 null。 |
| `cover_url` | string \| null | 封面图。 |
| `updated_at` | string \| null | 最近更新时间。 |
| `metrics` | CollectionMetrics | 抓取时的数据。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### CollectionMetrics

| 字段 | 类型 | 说明 |
|---|---|---|
| `videos` | integer \| null | 合集里的视频数。 |

## 返回 ChannelsCollection 的接口

- [视频号账号合集](https://okdata.online/zh/apis/wechat_channels/users/collections/list/) (`wechat_channels.list.user_collections`): $0.022/次 · 每页约 7 条结果
- [TikTok 账号合集](https://okdata.online/zh/apis/tiktok/users/playlists/list/) (`tiktok.list.user_playlists`): $0.0025/次 · 每页约 30 条结果
- [抖音合集详情](https://okdata.online/zh/apis/douyin/mixes/get/) (`douyin.mixes.get`): $0.0025/次
- [抖音短剧详情](https://okdata.online/zh/apis/douyin/series/get/) (`douyin.series.get`): $0.0025/次
- [YouTube 频道播放列表](https://okdata.online/zh/apis/youtube/channels/playlists/list/) (`youtube.channels.playlists.list`): $0.0025/次 · 每页约 30 条结果
- [B站 UP 主合集](https://okdata.online/zh/apis/bilibili/users/collections/list/) (`bilibili.list.user_collections`): $0.06/次 · 每页约 20 条结果
- [知乎用户专栏](https://okdata.online/zh/apis/zhihu/users/columns/list/) (`zhihu.list.user_columns`): $0.06/次 · 每页约 20 条结果
- [知乎用户收藏夹](https://okdata.online/zh/apis/zhihu/users/collections/list/) (`zhihu.list.user_collections`): $0.06/次 · 每页约 20 条结果
- [Instagram 精选快拍](https://okdata.online/zh/apis/instagram/users/highlights/list/) (`instagram.list.user_highlights`): $0.0035/次 · 每页约 10 条结果
- [抖音账号的短剧](https://okdata.online/zh/apis/douyin/users/series/list/) (`douyin.list.user_series`): $0.0025/次 · 每页约 20 条结果
- [抖音账号的合集](https://okdata.online/zh/apis/douyin/users/mixes/list/) (`douyin.list.user_mixes`): $0.0025/次 · 每页约 20 条结果
- [抖音短剧榜](https://okdata.online/zh/apis/douyin/series/trending/) (`douyin.trending.series`): $0.0025/次 · 每页约 16 条结果
- [知乎专栏搜索](https://okdata.online/zh/apis/zhihu/columns/search/) (`zhihu.search.columns`): $0.0025/次 · 每页约 20 条结果
- [微博用户的视频合集](https://okdata.online/zh/apis/weibo/users/collections/list/) (`weibo.list.user_collections`): $0.0025/次 · 每页约 20 条结果
- [YouTube Music 排行榜](https://okdata.online/zh/apis/youtube/music/charts/list/) (`youtube.list.music_charts`): $0.06/次 · 每页约 20 条结果
