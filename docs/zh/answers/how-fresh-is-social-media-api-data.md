网页版：https://okdata.online/zh/answers/how-fresh-is-social-media-api-data/

# 社媒数据接口返回的数据有多新？

> 抖音、微博热搜，TikTok 视频和 X 帖子的数据从接口拿到时有多新，怎么从每次返回里判断，以及按不同频率刷新要花多少钱。

**简短回答：**okdata 调用时会去平台读取，除非不久前有过同一个请求：那样会由结果缓存返回之前读到的数据（列表最多 30 分钟前，单条内容最多 1 小时前，账号资料最多 6 小时前）。每次返回都会记下数据是几点读的、是不是由缓存返回的。刷新一条 TikTok 视频的数据 $0.0025，一条 X 帖子 $0.0025，抖音热搜榜 $0.0025。

报告里写着竞品某条视频有 120 万播放。这是什么时候的数？答不上来的话，这个数就没多大用处。关于播放量看起来不对的争论，多数最后发现是两次读取的时间不一样。新鲜度是每一次返回自己的属性，好习惯是把时间戳和数字存在一起。

## 每次返回告诉你什么

- `meta.fetched_at`：数据从平台读取的时间。
- `meta.cached`：这次由结果缓存返回了之前对同一个请求读到的数据、没有重新读取时，为 `true`；这时 `fetched_at` 是之前那次读取的时间。

返回里的每个指标，都是 `fetched_at` 那一刻的快照。你读完之后点赞还在涨，已经拿到的数据不会自己更新。

```bash
curl -s -G "https://api.okdata.online/v1/x/get/post" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://x.com/user/status/1850000000000000000' \
  | jq '{fetched_at: .meta.fetched_at, cached: .meta.cached, metrics: .data.item.metrics}'
```

## 需要多新，要花多少

| 用途 | 接口 | 刷新频率 | 费用 |
|---|---|---|---|
| 跟踪热搜 | [抖音热搜榜](/zh/apis/douyin/trends/list/) | 每小时一次，跑一天 | $0.06 |
| 微博同理 | [微博热搜](/zh/apis/weibo/trends/list/) | 每小时一次，跑一个月 | $1.80 |
| 投放视频的数据 | [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | 100 条视频，每天一次，30 天 | $7.50 |
| 一条爆帖的传播 | [X 帖子详情](/zh/apis/x/posts/get/) | 每小时一次，持续 6 小时 | $0.015 |

大多数报告按天更新就够了。热搜是例外，几个小时就换一轮，按小时存快照，历史数据才有价值。

## 看着像过时、其实不是的情况

- **平台自己有延迟。** 有的平台按自己的节奏更新公开计数，隔一分钟读两次，差值可能比真实变化大，也可能完全一样。
- **平台不公开的数字。** 平台不展示的指标返回 null，`meta.unavailable` 会注明。null 不是旧值。
- **结果缓存。** 不久之内再发同一个请求，拿回的是之前那次读取，`meta.cached` 为 `true`：列表和搜索最多 30 分钟，单条内容或商品最多 1 小时，账号资料最多 6 小时。所以每 15 分钟查一次同一条帖子，大约一小时才会拿到一次新读数。全部时长见[请求说明](/zh/docs/requests/#结果缓存)。
- **你自己的缓存。** 表格或看板里存的是旧返回，显示的自然是旧数。每个数字旁边都标上 `fetched_at`。

要看数据随时间的变化，就按固定间隔去取，每次快照连同时间戳一起存，不要覆盖上一次的值。热搜的这种做法见[趋势研究](/zh/solutions/trend-research/)。

## 用到的接口

- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

- [okdata 文档：请求与返回（meta.fetched_at、meta.cached）](https://okdata.online/zh/docs/requests/) (读取于 2026-11-12)

更新于 2026-11-20
