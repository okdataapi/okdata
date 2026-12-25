网页版：https://okdata.online/zh/answers/douyin-videos-most-followers-gained/

# 抖音哪些视频涨粉最多？涨粉榜能拿到吗？

> 抖音涨粉视频榜列出最近 24 小时带来新粉丝最多的视频，带新增粉丝数、涨粉率、播放和作者。附 2026 年 12 月 7 日实跑：23 条视频一共带来 65 万新粉丝。

**简短回答：**直接拿抖音视频榜的涨粉榜。okdata 的抖音视频榜传 board=high_follow，$0.0025 一页约 9 条，view=full 会给出每条视频带来的新粉丝数和涨粉率（新粉 ÷ 播放）。12 月 7 日下午翻了 3 页，23 条视频一共带来 652,637 个新粉丝，单条中位 25,918 个，涨粉率中位 1.35%；前 13 条里有 4 条是反诈宣传。

播放高不一定涨粉。很多视频几百万播放，看完的人点个赞就划走了；有的视频播放不算多，却让很多人点了关注。想做账号，最该学的是后一种。

抖音有一个按涨粉排的视频榜，能看到每条视频带来了多少新粉丝，但没法导出，也存不下来。

## 用接口拿涨粉榜

| 要什么 | 接口 | 价格 |
|---|---|---|
| 涨粉、低粉爆款、高点赞率、高完播四个视频榜 | [抖音视频榜](/zh/apis/douyin/videos/trending/) | $0.0025 |

`board` 传 `high_follow` 就是涨粉榜。每页约 9 条，翻页用 `page.next_cursor`。加 `view=full` 返回新增粉丝数（`ext.new_followers`）、涨粉率（`ext.follow_rate`，新粉 ÷ 播放）、点赞率和视频时长。

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_follow&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

不写代码的话，可以看我们每天存档的[抖音榜单](/zh/tools/hot-search/douyin/)里的涨粉榜。

## 实跑：2026 年 12 月 7 日下午

翻了 3 页，23 条视频，3 次调用 $0.0075：

| 指标 | 结果 |
|---|---|
| 新增粉丝 | 合计 652,637，单条中位 25,918，最多 86,669 |
| 涨粉率（新粉 ÷ 播放） | 中位 1.35%，即每 100 次播放带来约 1.4 个新粉 |
| 播放 | 中位 150 万 |

几点观察：

- **涨粉第一的视频，播放并不是最高的**：带来 86,669 个新粉的那条播放 418 万，同一批里还有 548 万播放的，只涨了 5.9 万。
- **反诈题材很能涨粉**：新粉最多的前 13 条里，有 4 条是反诈宣传，单条都带来 2.4 万到 5.7 万新粉。
- **有教学、有系列的内容涨粉**：英语语法合集、西游记系列剧情，都是看完一条想看下一条的类型。
- **几条讲「抖音推流规则」的视频**也在榜上，但播放和涨粉都不大，排在后面。

榜单里显示的作者粉丝数可能还没更新到上榜之后，看涨了多少粉，以 `new_followers` 为准。

## 怎么用

- **找能涨粉的选题**：每天存一份，看哪类内容反复带来大量新粉；
- **对照自己的视频**：拿新增粉丝 ÷ 播放算涨粉率，和 1.35% 比一比；
- **和其他榜一起看**：[低粉爆款](/zh/answers/douyin-low-fan-viral-videos/)看小号怎么爆，[高点赞率](/zh/answers/douyin-high-like-rate-videos/)看什么让人喜欢，涨粉榜看什么让人关注。

新 key 自带 $0.20 试用额度，够把这个榜拉很多遍。

## 用到的接口

- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/) `douyin.videos.trending`：$0.0025/次 · 每页约 9 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音点赞率高的视频怎么找？点赞率怎么算？](https://okdata.online/zh/answers/douyin-high-like-rate-videos/)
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

这个问题出现过的地方（读取于 2026-12-07）：

- https://okdata.online/zh/tools/hot-search/douyin/

更新于 2026-12-07
