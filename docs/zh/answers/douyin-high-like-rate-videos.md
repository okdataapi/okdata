网页版：https://okdata.online/zh/answers/douyin-high-like-rate-videos/

# 抖音点赞率高的视频怎么找？点赞率怎么算？

> 抖音高点赞率视频榜列出最近 24 小时点赞 ÷ 播放最高的视频，带播放、点赞、点赞率、作者粉丝和时长。附 2026 年 12 月 6 日实跑：27 条，点赞率中位 7.3%。

**简短回答：**点赞率 = 点赞 ÷ 播放。直接拿抖音视频榜的高点赞率榜：okdata 的抖音视频榜传 board=high_like，$0.0025 一页约 9 条，每条带播放、点赞、作者粉丝数，view=full 还直接给出点赞率和视频时长。12 月 6 日下午翻了 3 页，27 条视频点赞率中位 7.3%、最低 4.9%；同一个接口的低粉爆款榜和高完播榜，前两天的点赞率中位都在 2.9% 左右。

播放量说明有多少人刷到，点赞率（点赞 ÷ 播放）说明刷到的人里有多少真喜欢。做内容的人看点赞率，是想知道什么样的视频能让人忍不住点一下；做投放的人看，是想避开只有播放、没人买账的内容。

抖音 App 里看不到点赞率，只能自己拿点赞除以播放，而单条视频的播放量又不是每个地方都看得到。抖音有一个按点赞率排的视频榜，但没法导出，也存不下历史。

## 用接口拿高点赞率榜

| 要什么 | 接口 | 价格 |
|---|---|---|
| 高点赞率、低粉爆款、高完播、涨粉四个视频榜 | [抖音视频榜](/zh/apis/douyin/videos/trending/) | $0.0025 |

`board` 传 `high_like` 就是高点赞率榜。每页约 9 条，翻页用上一页返回的 `page.next_cursor`。加 `view=full` 会多返回点赞率（`ext.like_rate`）、视频时长（`ext.duration_ms`）和带来的新粉丝数，不用自己算。

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_like&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

不写代码的话，可以看我们每天存档的[抖音榜单](/zh/tools/hot-search/douyin/)里的高点赞率榜。

## 实跑：2026 年 12 月 6 日下午

翻了 3 页，27 条视频，3 次调用 $0.0075：

| 指标 | 结果 |
|---|---|
| 点赞率 | 中位 7.3%，最低 4.9%，最高 11.8%，4 条超过 10% |
| 作者粉丝数 | 中位 2,327，17 位不到 1 万 |
| 播放 | 中位 489 万，最少 185 万 |
| 视频时长（21 条有时长） | 中位约 17 秒，最长 2 分 46 秒 |

作为对照，同一个接口我们前两天拉过另外两个榜：[低粉爆款榜](/zh/answers/douyin-low-fan-viral-videos/)和[高完播榜](/zh/answers/douyin-high-completion-rate-videos/)，点赞率中位都在 2.9% 左右。高点赞率榜的视频，平均每 100 个看过的人有 7 个点了赞。

几点观察：

- **小号多**：27 条里 17 个作者粉丝不到 1 万，点赞率最高（11.8%）的那条，作者只有 247 个粉丝。点赞率高靠的是内容，不靠粉丝基础。
- **不全是短视频**：多数在 20 秒内，但也有 2 分多钟的校园文艺汇演和综艺片段上榜，内容够好，长一点也有人点赞。
- **题材**：从文案看，宠物、孩子、舞蹈翻跳和校园日常居多。

## 怎么用

- **当选题参考**：每天存一份，几周后看哪些题材反复上榜；
- **当达人筛选条件**：在达人后台看到的平均点赞率低于 3%，说明他的内容普遍只是被刷到；高于 5% 的值得多看一眼；
- **对照自己的视频**：拿点赞 ÷ 播放算一下，和这个榜的 4.9% 下限比一比。

新 key 自带 $0.20 试用额度，够把这个榜拉很多遍。

## 用到的接口

- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/) `douyin.videos.trending`：$0.0025/次 · 每页约 9 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音哪些视频涨粉最多？涨粉榜能拿到吗？](https://okdata.online/zh/answers/douyin-videos-most-followers-gained/)
- [抖音完播率高的视频怎么找？完播榜能导出吗？](https://okdata.online/zh/answers/douyin-high-completion-rate-videos/)
- [抖音低粉爆款怎么找？能批量导出吗？](https://okdata.online/zh/answers/douyin-low-fan-viral-videos/)
- [怎么找抖音某个品类的爆款视频？](https://okdata.online/zh/answers/douyin-category-viral-videos/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-06）：

- https://okdata.online/zh/tools/hot-search/douyin/

更新于 2026-12-06
