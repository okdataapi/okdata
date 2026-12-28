网页版：https://okdata.online/zh/answers/youtube-view-count-api/

# 怎么根据链接拿到 YouTube 视频的播放量和点赞数？

> 不用建 Google Cloud 项目，根据链接读取任意公开 YouTube 视频的播放、点赞和评论数。每次查询的价格、curl 示例，以及官方 API 什么时候更省。

**简短回答：**把链接交给 okdata 的 YouTube 视频详情接口（/v1/youtube/get/video），读 metrics.views、metrics.likes 和 metrics.comments：每个视频 $0.005，普通链接、youtu.be 短链和 Shorts 链接都能用，不需要 Google key。已经有 Google Cloud 项目的话，官方 videos.list 返回同样的数字，只消耗 1 个配额单位。

一家代理公司给客户投了 40 条 YouTube 合作视频，每天早上要报播放量。现在是有人挨个点开链接，把数字抄进表格。头一周还行，后来总有哪天会忘。给每个链接定时调用一次接口，就不用再靠人记了。

## 一个链接一次调用

[YouTube 视频详情](/zh/apis/youtube/videos/get/)接收 `url`（普通观看链接、`youtu.be`、`/shorts/`、`/embed/`、`/live/` 都可以）或 `id`。返回 `title`、`published_at`、频道名称和 handle，简介放在 `text` 里，各项数字在 `metrics` 下。

```bash
curl -s -G "https://api.okdata.online/v1/youtube/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://www.youtube.com/watch?v=dQw4w9WgXcQ" \
  -d fields=id,title,published_at,metrics.views,metrics.likes,metrics.comments
```

响应里还有 `meta.fetched_at`，和数字一起存下来。播放量只有配上读取时间才有意义。

## 每天 40 个视频要花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 查一个视频一次 | 1 | $0.005 |
| 40 个视频，每天一次，持续 30 天 | 1,200 | $6.00 |
| 1,000 次查询 | 1000 | $5.00 |

视频已经不存在（`not_found`）或调用出错，只要请求到了平台，都照常计费。

## 官方 API 的账要算清楚

单看这个任务，Google 的 YouTube Data API 很难被比下去。`videos.list` 每次 1 个配额单位，一次最多查 50 个 ID，每个项目每天免费 10,000 单位（见[配额表](https://developers.google.com/youtube/v3/determine_quota_cost)）。40 个视频的日报一天只用 1 个单位。能建 Google Cloud 项目、能保管好 API key，就用官方的。

下面几种情况，用 okdata 更合适：

- 不想维护 Google Cloud 项目，也不想操心配额和密钥；
- 同一份报表还要跟踪 TikTok 和 X 的帖子，希望一个 key、一种返回格式；
- 由 AI 智能体通过 [MCP 服务](/zh/mcp/)在一个更大的任务里顺手查数字。

## 容易忽略的地方

- **没有订阅数。** 不返回频道的订阅人数，`author.followers` 为 null，并写在 `meta.unavailable` 里。
- **没有分享和收藏数。** YouTube 不公开展示，所以是 null。
- **隐藏的点赞。** 作者隐藏了点赞数时，`metrics.likes` 可能是 null。
- **只有当下的快照。** 没有历史数据接口，要定时调用，自己攒时间序列。
- **额外字段按需要。** 加 `view=full` 会多出 `ext.duration_ms`、`ext.genre` 和 `ext.is_paid_promotion`。

想搭一套更完整的监测，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [找 YouTube 博主合作前，怎么看他的订阅者现在还看不看新视频？](https://okdata.online/zh/answers/youtube-views-per-subscriber-sponsorship/)
- [有没有不受每天搜索次数限制的 YouTube 搜索 API？能只搜某一个频道吗？](https://okdata.online/zh/answers/youtube-video-search-api/)
- [按千次播放给剪辑手结算，怎么统计 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的播放量？](https://okdata.online/zh/answers/clipper-payout-view-tracking/)
- [怎么让 Claude 读懂并总结一个 YouTube 视频？](https://okdata.online/zh/answers/summarize-youtube-video-claude/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://stackoverflow.com/questions/78016299
- https://stackoverflow.com/questions/65602234

更新于 2026-11-12
