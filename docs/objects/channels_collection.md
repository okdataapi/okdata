# ChannelsCollection

> A collection (playlist) of a WeChat Channels account.

Canonical page: https://okdata.online/docs/objects/channels_collection/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The collection's ID; pass it as is to the endpoint that lists its videos. |
| `name` | string | Name of the collection. |
| `description` | string \| null | What the collection says it is about; null when nothing. |
| `cover_url` | string \| null | Cover image. |
| `updated_at` | string \| null | When the collection was last updated. |
| `metrics` | CollectionMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### CollectionMetrics

| Field | Type | Description |
|---|---|---|
| `videos` | integer \| null | Videos in the collection. |

## Endpoints that return a ChannelsCollection

- [WeChat Channels account collections](https://okdata.online/apis/wechat_channels/users/collections/list/) (`wechat_channels.list.user_collections`): $0.022 per call · about 7 results per page
- [TikTok account playlists](https://okdata.online/apis/tiktok/users/playlists/list/) (`tiktok.list.user_playlists`): $0.0025 per call · about 30 results per page
- [Douyin collection detail](https://okdata.online/apis/douyin/mixes/get/) (`douyin.mixes.get`): $0.0025 per call
- [Douyin short drama detail](https://okdata.online/apis/douyin/series/get/) (`douyin.series.get`): $0.0025 per call
- [YouTube channel playlists](https://okdata.online/apis/youtube/channels/playlists/list/) (`youtube.channels.playlists.list`): $0.0025 per call · about 30 results per page
- [Bilibili account collections](https://okdata.online/apis/bilibili/users/collections/list/) (`bilibili.list.user_collections`): $0.06 per call · about 20 results per page
- [Zhihu user columns](https://okdata.online/apis/zhihu/users/columns/list/) (`zhihu.list.user_columns`): $0.06 per call · about 20 results per page
- [Zhihu user collections](https://okdata.online/apis/zhihu/users/collections/list/) (`zhihu.list.user_collections`): $0.06 per call · about 20 results per page
- [Instagram story highlights](https://okdata.online/apis/instagram/users/highlights/list/) (`instagram.list.user_highlights`): $0.0035 per call · about 10 results per page
- [Douyin account's short dramas](https://okdata.online/apis/douyin/users/series/list/) (`douyin.list.user_series`): $0.0025 per call · about 20 results per page
- [Douyin account's collections](https://okdata.online/apis/douyin/users/mixes/list/) (`douyin.list.user_mixes`): $0.0025 per call · about 20 results per page
- [Douyin short-drama board](https://okdata.online/apis/douyin/series/trending/) (`douyin.trending.series`): $0.0025 per call · about 16 results per page
- [Zhihu column search](https://okdata.online/apis/zhihu/columns/search/) (`zhihu.search.columns`): $0.0025 per call · about 20 results per page
- [A Weibo account's video collections](https://okdata.online/apis/weibo/users/collections/list/) (`weibo.list.user_collections`): $0.0025 per call · about 20 results per page
- [YouTube Music charts](https://okdata.online/apis/youtube/music/charts/list/) (`youtube.list.music_charts`): $0.06 per call · about 20 results per page
