网页版：https://okdata.online/zh/answers/douyin-high-completion-rate-videos/

# 抖音完播率高的视频怎么找？完播榜能导出吗？

> 抖音高完播率视频榜列出最近 24 小时完播表现最好的视频，带播放、点赞、作者粉丝和视频时长。附 2026 年 12 月 5 日实跑：28 条，标了时长的 20 条全在 30 秒内。

**简短回答：**直接拿抖音视频榜的高完播榜。okdata 的抖音视频榜传 board=high_completion，$0.0025 一页约 9 条，每条带文案、播放、点赞、作者粉丝数，view=full 还有视频时长和点赞率，可以翻页存成表格。12 月 5 日下午翻了 3 页，28 条视频里标了时长的 20 条全部不到 30 秒，中位 13.8 秒；作者粉丝中位数只有 2974。

完播率是抖音推荐里很看重的一个指标：看完的人越多，越容易被推给更多人。想学「怎么让人看完」，最直接的办法是看最近完播最好的视频都长什么样。

抖音不对外公开单条视频的完播率，但有一个按完播表现排的视频榜，创作者后台和一些数据网站能看到，只是没法批量导出、也存不下历史。

## 用接口拿高完播榜

| 要什么 | 接口 | 价格 |
|---|---|---|
| 高完播、低粉爆款、高点赞率、涨粉四个视频榜 | [抖音视频榜](/zh/apis/douyin/videos/trending/) | $0.0025 |

`board` 传 `high_completion` 就是高完播榜。每页约 9 条，翻页用上一页返回的 `page.next_cursor`。加 `view=full` 会多返回视频时长（`ext.duration_ms`）、点赞率（`ext.like_rate`）和带来的新粉丝数。

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_completion&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

不写代码的话，可以看我们每天存档的[抖音榜单](/zh/tools/hot-search/douyin/)里的高完播榜。

## 实跑：2026 年 12 月 5 日下午

翻了 3 页，28 条视频，3 次调用 $0.0075：

| 指标 | 结果 |
|---|---|
| 视频时长（20 条有时长） | 全部不到 30 秒，中位 13.8 秒，13 条不超过 15 秒 |
| 作者粉丝数 | 中位 2,974，16 位不到 1 万 |
| 播放 | 中位 543 万 |
| 点赞率（点赞 ÷ 播放） | 中位约 2.9% |

几点观察：

- **短是第一条**：没有一条超过 30 秒。想冲完播，先把时长压下来。
- **小号照样上榜**：28 条里 16 个作者粉丝不到 1 万，最少的只有 87 个粉丝。完播看的是内容本身，跟账号大小关系不大。
- **大号也在**：播放最高的两条是两家央媒发的同一个新闻（改装电摩进校园做交通安全教育），说明这个榜不排斥大账号，只看完播表现。
- **题材**：从文案看，宠物、孩子、生活里的意外瞬间居多。

## 怎么用

- **拆开头**：把上榜视频的前 3 秒单独记下来，看它们怎么让人不划走；
- **对照自己的时长**：如果你的视频普遍 1 分钟以上，可以先剪一版 15 秒的试试；
- **和低粉爆款榜一起看**：[低粉爆款](/zh/answers/douyin-low-fan-viral-videos/)看的是小号怎么爆，高完播看的是怎么让人看完，两边都上榜的选题最值得学。

新 key 自带 $0.20 试用额度，够把这个榜拉很多遍。

## 用到的接口

- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/) `douyin.videos.trending`：$0.0025/次 · 每页约 9 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音哪些视频涨粉最多？涨粉榜能拿到吗？](https://okdata.online/zh/answers/douyin-videos-most-followers-gained/)
- [抖音点赞率高的视频怎么找？点赞率怎么算？](https://okdata.online/zh/answers/douyin-high-like-rate-videos/)
- [抖音低粉爆款怎么找？能批量导出吗？](https://okdata.online/zh/answers/douyin-low-fan-viral-videos/)
- [怎么找抖音某个品类的爆款视频？](https://okdata.online/zh/answers/douyin-category-viral-videos/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-05）：

- https://okdata.online/zh/tools/hot-search/douyin/

更新于 2026-12-05
