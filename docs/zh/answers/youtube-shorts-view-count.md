网页版：https://okdata.online/zh/answers/youtube-shorts-view-count/

# 怎么用 API 查 YouTube Shorts 短视频的播放量？

> 直接用 /shorts/ 链接读取任意公开 YouTube Shorts 的播放、点赞和评论数，每天跟踪一次达人投放，再拉评论。价格和代码。

**简短回答：**把 /shorts/ 链接交给 okdata 的 YouTube 视频详情接口，它会像普通视频一样返回这条 Shorts 的播放、点赞和评论数，每查一次 $0.005。25 条 Shorts 每天查一次、连查一周共 $0.875；Shorts 下面的评论用 YouTube 视频评论接口拉，每页 $0.0025。

一个护肤品牌找了 8 位达人发了 25 条 Shorts，投放结束前每天都要一张播放量表。链接都长这样：`youtube.com/shorts/abc123XYZ00`。官方的数据报告接口只覆盖你自己的频道，达人也不会把账号交出来。你能读到的是公开数字，也就是任何人在 Shorts 下面都能看到的那个数。

## Shorts 链接直接能用

[YouTube 视频详情](/zh/apis/youtube/videos/get/)直接接收 `/shorts/` 链接，不用先改写成普通观看链接：

```bash
curl -s -G "https://api.okdata.online/v1/youtube/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://www.youtube.com/shorts/abc123XYZ00" \
  -d fields=id,title,author.name,published_at,metrics.views,metrics.likes,metrics.comments
```

加上 `view=full`，`ext.duration_ms` 会告诉你时长。Shorts 在底层就是一条普通视频记录，返回的字段完全一样。

## 看看评论区怎么说

同一个 11 位 ID 传给 [YouTube 视频评论](/zh/apis/youtube/videos/comments/list/)，就能按热门或最新读评论，带点赞和回复数。观众到底有没有注意到产品，往往要去 Shorts 的评论区里找答案。

## 一次投放的费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一条 Shorts 查一次 | 1 | $0.005 |
| 25 条 Shorts，每天一次，连续 7 天 | 175 | $0.875 |
| 25 条各拉前 2 页评论 | 50 | $0.125 |

## 怎么看这些数字才公平

- YouTube 在 2025 年调整了 Shorts 播放量的统计方式，开始播放和重播都会计入。所以 Shorts 的数字放在长视频旁边会显得偏高，Shorts 只和 Shorts 比。
- 没有历史数据接口，每次调用都是一张快照。每行数据都记下 `meta.fetched_at`，曲线自己画。
- 不返回达人的订阅数（`author.followers` 为 null），衡量触达看播放量，别看频道大小。
- 搜索结果不会标明哪些是 Shorts。搜索里 `ext.length_s` 很短只能算线索，不能算证据。

## 什么时候用别的办法

- **自己的频道或你代运营的频道。** YouTube 数据分析里有观众看不到的 Shorts 指标，比如互动观看次数和留存，公开数据替代不了。
- **Shorts 数量多，又有 Google 项目。** 官方 `videos.list` 一个配额单位能查 50 个 ID 的 `viewCount`，愿意维护 Google Cloud 项目的话更便宜。
- **就几条，看一次。** 直接打开看数字。

要把同一次投放在 TikTok 和 X 上的表现一起跟踪，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [怎么让 Claude 读懂并总结一个 YouTube 视频？](https://okdata.online/zh/answers/summarize-youtube-video-claude/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [找 YouTube 博主合作前，怎么看他的订阅者现在还看不看新视频？](https://okdata.online/zh/answers/youtube-views-per-subscriber-sponsorship/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://stackoverflow.com/questions/75395085

更新于 2026-11-12
