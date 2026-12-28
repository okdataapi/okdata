网页版：https://okdata.online/zh/answers/youtube-api-cost-per-1000/

# 通过 API 拿 1000 条 YouTube 视频或评论要多少钱？

> 1000 条 YouTube 搜索结果、频道视频或评论各要多少钱：官方配额内不收费但有上限，数据 API 按页计费。附 2026 年 12 月 18 日实测的每页条数。

**简短回答：**在 okdata 上，1000 条 YouTube 关键词搜索结果 $0.25，1000 条频道上传视频 $0.085，1000 条评论 $0.125；按页计费，搜索每页 20 条 $0.005，频道视频每页 30 条 $0.0025，评论每页 20 条 $0.0025。官方 YouTube Data API 读这些数据不收钱，限制在配额：每个项目每天最多 100 次搜索。

出海品牌做海外投放复盘，常见的需求是：把某个品类在 YouTube 上的 1000 条测评视频拉下来，再挑播放最高的一条，导出 1000 条评论做情绪分析。花多少钱，关键不在 YouTube，而在你用的服务怎么计数：按次、按额度还是按结果。下面把几种路子放在一起算，每页条数是实测的，不是估的。

## 1000 条 YouTube 视频和评论要多少钱

| 任务 | 官方 YouTube Data API | okdata 每次调用 | 每次返回条数（2026-12-18 实测） | okdata 每 1000 条 |
|---|---|---|---|---|
| 关键词搜视频（[YouTube 视频搜索](/zh/apis/youtube/videos/search/)） | 不收钱；每个项目每天最多 100 次 `search.list`，每翻一页算一次 | $0.005 | 20 | $0.25 |
| 频道上传的视频（[频道视频列表](/zh/apis/youtube/channels/videos/list/)） | 不收钱；列表接口每页 1 个配额单位，每天共 1 万个 | $0.0025 | 30 | $0.085 |
| 一条视频的评论（[视频评论](/zh/apis/youtube/videos/comments/list/)） | 不收钱；`commentThreads.list` 每次 1 个单位、最多 100 条评论串，1000 条约 10 个单位 | $0.0025 | 20 | $0.125 |

okdata 的每 1000 条按整次调用向上取整：频道视频每页 30 条，1000 条要 34 次。官方一列来自谷歌的 [Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) 和 [commentThreads.list 文档](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list)，2026 年 12 月 18 日读取。谷歌不卖额外配额，所以超过每日上限以后不是“更贵”，而是当天用不了，要等第二天，或者去走配额审核。

已经知道视频 ID、只要播放量点赞这些数据的话，官方 `videos.list` 更划算：一次最多 50 个 ID，只扣 1 个单位。okdata 的[视频详情](/zh/apis/youtube/videos/get/)每次 $0.005，1000 条视频是 $5.00。

## 其他几类服务怎么计费

除了官方和 okdata，常见的还有三类。它们没有一个统一的 YouTube 单价，只能按各自的计费方式自己折算：

| 服务类型 | 怎么计费 | 怎么折算成 1000 条 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个固定价格，一次返回一页 | 单次价格 ÷ 每页条数 × 1000 | 你的查询实际每页返回多少条；搜索、评论、详情是不是不同价 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定次数或点数 | 月费 ÷ 额度用满时能拿到的条数 | 能不能用满：只用一半，实际单价就是算出来的两倍 |
| 按结果计费的爬虫平台 | 每 1000 条结果一个价，有的另收计算资源或代理费用 | 每 1000 条的标价，加上另收的计算和代理费用 | 每次运行的最低收费，以及实际返回比要求少的情况 |

## 我们怎么算的

2026 年 12 月 18 日，我们用测试 key 对每个接口各调一次，数返回了多少条：

- 搜 “standing desk review”：返回 20 条视频，带标题、频道和播放量，扣费 $0.005。
- NASA 频道的上传列表：返回 30 条视频，扣费 $0.0025。
- 一条播放约 296 万的测评视频，评论第一页：返回 20 条一级评论，每条带点赞数和回复数，扣费 $0.0025。

每 1000 条 = 单次价格 ÷ 每次条数 × 1000，按整次调用向上取整。不同查询的每页条数可能不同，上面是这几次调用的实际结果。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/youtube/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=wZi903mkis0
```

新注册的账户一般自带 $0.20 试用额度。要翻页，把返回里的 cursor 传回去；整条视频的评论导成表格，见[导出 YouTube 评论到 CSV](/zh/answers/export-youtube-comments-csv/)里的脚本。

## 相关

- [YouTube Data API 免费吗？](/zh/answers/youtube-data-api-quota-cost/)：每个接口扣多少配额，免费额度什么时候够用。
- [抖音、小红书、X、YouTube 每 1000 条帖子多少钱](/zh/answers/social-media-posts-cost-per-1000/)
- [各平台每 1000 条评论多少钱](/zh/answers/social-media-comments-cost-per-1000/)
- [YouTube 搜索配额几下就用完了](/zh/answers/youtube-search-quota-exceeded/)

## 用到的接口

- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频
- [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [有没有不受每天搜索次数限制的 YouTube 搜索 API？能只搜某一个频道吗？](https://okdata.online/zh/answers/youtube-video-search-api/)
- [怎么用 YouTube 视频字幕做一个 RAG 问答机器人？](https://okdata.online/zh/answers/youtube-transcripts-rag-chatbot/)
- [找 YouTube 博主合作前，怎么看他的订阅者现在还看不看新视频？](https://okdata.online/zh/answers/youtube-views-per-subscriber-sponsorship/)
- [按千次播放给剪辑手结算，怎么统计 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的播放量？](https://okdata.online/zh/answers/clipper-payout-view-tracking/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

- [YouTube Data API：Quota Calculator（2026-12-03 更新）](https://developers.google.com/youtube/data/determine_quota_cost) (读取于 2026-12-18)
- [YouTube Data API 接口文档：commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (读取于 2026-12-18)
- [YouTube Data API 接口文档：videos.list](https://developers.google.com/youtube/data/reference/rest/v3/videos/list) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.google.com/youtube/data/determine_quota_cost

更新于 2026-12-18
