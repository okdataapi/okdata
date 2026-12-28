网页版：https://okdata.online/zh/answers/youtube-data-api-quota-cost/

# YouTube Data API 免费吗？每个接口扣多少配额？

> YouTube Data API 不收钱但限量：每个项目每天 1 万个配额单位，另加 100 次搜索。各接口扣多少配额、免费额度什么时候够用、不够用时按次付费要多少钱。

**简短回答：**YouTube Data API 不收费，但按配额限量，配额覆盖不到的部分可以交给按次计费的 okdata：每个 Google Cloud 项目每天只有 100 次 search.list 搜索和 1 万个配额单位，多数读取接口每次扣 1 个单位，谷歌也不卖额外配额；okdata 不设每日配额，搜索每页 20 条结果 $0.005。评论这一块官方配额很宽裕：1000 条评论串大约只用掉每天 1 万单位里的 10 个，在 okdata 上是 $0.125。

假设你在做一个卖到美国的升降桌品牌，每天早上要看 40 个关键词在 YouTube 上的新测评，每个词翻 3 页；再把最新 20 条测评视频的评论拉下来做情绪分析；另外盯着 500 条已经在跟的视频的播放量。先别急着找付费服务：这些活谷歌官方 API 大多免费就能干，真正卡住的只有搜索。

## YouTube Data API 配额和消耗（谷歌文档，2026 年 12 月 18 日读取）

YouTube Data API 不按钱算，按配额单位算。默认每个项目每天有 100 次 `search.list`、100 次 `videos.insert`，其余所有接口合用 1 万个单位，太平洋时间零点重置。每个请求至少扣 1 个单位，无效请求也算。下表来自谷歌的 [Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) 和各接口文档：

| 接口 | 配额消耗 | 说明 |
|---|---|---|
| `search.list` | 每次 1，单独一个每天 100 次的配额桶 | 每多翻一页就多算一次 |
| `videos.list` | 1 个单位 | 一次最多传 50 个视频 ID |
| `channels.list`、`playlistItems.list`、`playlists.list` | 1 个单位 | 频道信息和上传列表 |
| `commentThreads.list`、`comments.list` | 1 个单位 | 每页最多 100 条评论串（默认 20）；公开评论只要 API key，不用 OAuth |
| `liveChatMessages.list` | 5 个单位 | |
| `captions.list` | 50 个单位 | |
| `captions.download` | 200 个单位 | 需要有这条视频字幕的编辑权限 |
| `captions.insert`、`captions.update` | 400、450 个单位 | |
| 大部分写操作（新增、修改、删除、点赞） | 50 个单位 | `videos.insert` 另有每天 100 次的配额桶 |

官方没有付费档，也没有价目表。想要比默认更多的配额，先得通过 API 合规审核，再提交 Audit and Quota Extension Form，流程见[审核说明](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits)。这一步要填表说明用途，谷歌只说会尽快联系，没有承诺多久。

## 免费额度什么时候够用

- **已知视频的评论**：每页 100 条，1000 条评论串大约 10 个单位，每天 1 万单位能拉很多评论。
- **一批视频的数据**：`videos.list` 一次 50 个 ID 只扣 1 个单位，500 条视频的播放量和点赞数一共 10 个单位。
- **大量搜索不够用**：不管另外 1 万个单位还剩多少，`search.list` 每天就是 100 次。上面那个品牌 40 个词各翻 3 页，一早上要 120 次，跑到第 100 次就停了。怎么办见[搜索配额用完之后](/zh/answers/youtube-search-quota-exceeded/)。
- **别人视频的字幕拿不到**：`captions.download` 要有视频的字幕编辑权限，不是你管理的视频会失败，原因见[字幕下载报 403](/zh/answers/youtube-captions-download-403/)。

## 同样的活在 okdata 上要多少钱

okdata 没有每日配额，按调用计费，每次调用返回一页：

| 任务 | YouTube Data API | okdata |
|---|---|---|
| 一天 120 次关键词搜索，每次一页 | 100 次后要等到太平洋时间零点 | $0.60，用 [YouTube 视频搜索](/zh/apis/youtube/videos/search/) |
| 一条视频的 1000 条评论 | 约 10 个单位，不收钱 | $0.125（[视频评论](/zh/apis/youtube/videos/comments/list/)翻 50 页） |
| 50 个频道各取一页最新上传 | 50 个单位，不收钱 | $0.125，用[频道视频列表](/zh/apis/youtube/channels/videos/list/)，每页 30 条 |
| 500 条已知视频的详情 | 10 个单位，不收钱 | $2.50，用[视频详情](/zh/apis/youtube/videos/get/) |

实话说：评论和已知视频的数据，官方 API 更省钱。okdata 值得花钱的地方是每天超过 100 次的搜索、等不了配额审核的项目，以及同一套脚本还要顺带查抖音、小红书、TikTok 时只用一把 key。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/youtube/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=standing desk review"
```

返回一页 20 条视频，带标题、链接、频道和播放量，以及翻下一页用的 cursor。新注册的账户一般自带 $0.20 试用额度，各接口价格见[价格页](/zh/pricing/)。

## 相关

- [1000 条 YouTube 视频和评论要多少钱](/zh/answers/youtube-api-cost-per-1000/)：官方配额和按页价格放在一起比。
- [YouTube 搜索配额几下就用完了](/zh/answers/youtube-search-quota-exceeded/)：搜索交给按页计费的接口，`videos.list` 继续用来拿数据。
- [官方 API 还是数据 API？](/zh/compare/official-apis-vs-data-apis/)：两者在准入、限制和价格上的对比。

## 用到的接口

- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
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
- [YouTube Data API Overview：配额说明（2026-12-03 更新）](https://developers.google.com/youtube/data/getting-started) (读取于 2026-12-18)
- [YouTube Data API 接口文档：search.list](https://developers.google.com/youtube/data/reference/rest/v3/search/list) (读取于 2026-12-18)
- [YouTube Data API 接口文档：commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (读取于 2026-12-18)
- [YouTube Data API 接口文档：videos.list](https://developers.google.com/youtube/data/reference/rest/v3/videos/list) (读取于 2026-12-18)
- [YouTube Data API 接口文档：captions.download](https://developers.google.com/youtube/data/reference/rest/v3/captions/download) (读取于 2026-12-18)
- [YouTube API Services：配额与合规审核（2026-11-23 更新）](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.google.com/youtube/data/determine_quota_cost
- https://developers.google.com/youtube/data/getting-started

更新于 2026-12-18
