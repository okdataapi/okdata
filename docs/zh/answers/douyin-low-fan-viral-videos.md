网页版：https://okdata.online/zh/answers/douyin-low-fan-viral-videos/

# 抖音低粉爆款怎么找？能批量导出吗？

> 抖音的低粉爆款榜（小号爆款）列出粉丝不多、视频却突然火了的作品，带播放、点赞、作者粉丝数。附 2026 年 12 月 4 日的实跑：23 条视频，作者粉丝中位数 9227，点赞中位数 24.5 万。

**简短回答：**直接拿抖音视频榜的低粉爆款榜。okdata 的抖音视频榜传 board=low_fan，$0.0025 一页约 9 条，每条带文案、播放、点赞、作者昵称和粉丝数，可以翻页、存成表格。12 月 4 日下午我们翻了 3 页，23 条视频的作者粉丝中位数 9227、最少 1168，点赞中位数 24.5 万，点赞是作者粉丝数的 33 倍（中位数）。

「低粉爆款」指的是作者粉丝不多，视频却突然火了。做内容的人爱看它，因为这种视频火靠的是选题和内容本身，不是账号积累，最值得学；做投放的人爱看它，因为这些作者往往报价还没涨。

抖音创作者后台和第三方榜单里都能看到小号爆款，但一般只能在页面上翻，没法导出，也很难每天存一份对比。

## 用接口拿低粉爆款榜

| 要什么 | 接口 | 价格 |
|---|---|---|
| 低粉爆款、高点赞率、高完播、涨粉四个视频榜 | [抖音视频榜](/zh/apis/douyin/videos/trending/) | $0.0025 |
| 按关键词搜同类视频，按点赞排 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | $0.022 |

`board` 传 `low_fan` 就是低粉爆款榜（也是默认值），另外三个是 `high_like`（高点赞率）、`high_completion`（高完播）、`high_follow`（涨粉）。每页约 9 条，翻页用上一页返回的 `page.next_cursor`。

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=low_fan" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

不想写代码，可以直接看我们每天更新的[抖音低粉爆款榜](/zh/tools/hot-search/douyin/videos-low-fan/)，往日榜单按天存档。

## 实跑：2026 年 12 月 4 日下午

翻了 3 页，去重后 23 条视频，共 3 次调用：

| 指标 | 中位数 | 范围 |
|---|---|---|
| 作者粉丝数 | 9,227 | 1,168 ～ 61,043 |
| 播放 | 799 万 | 195 万 ～ 2161 万 |
| 点赞 | 24.5 万 | 5.7 万 ～ 80.6 万 |
| 点赞 ÷ 作者粉丝数 | 33 倍 | 2.8 ～ 190 倍 |

23 个作者里有 12 个粉丝不到 1 万。倍数最高的是一条只有一句话文案的视频，作者 3250 个粉丝，点赞 61.7 万，是粉丝数的 190 倍。

几点观察：

- **内容以宠物和生活搞笑为主**：会飞的泰迪、给猫做表情包、狗狗舔人，23 条里宠物就占了好几条，商品种草类很少。
- **榜单按最近 24 小时的表现排，不是按发布时间**：这批视频发布于 11 月 27 日到 12 月 2 日，有的已经发了 5 天才冲上来。
- **点赞率不算高**：点赞 ÷ 播放的中位数约 2.9%，这些视频是被大量推荐出去的，并不是小圈子里的高互动。

## 怎么用

- **每天存一份**：榜单每天变，存下来几周就能看出哪类选题反复上榜；
- **拿上榜作者去做达人筛选**：粉丝少、单条爆过的作者，再用视频搜索看他们其余作品是不是稳定；
- **按品类过滤**：榜单不分品类，想看自己行业，先用文案和话题筛，或者直接用[视频搜索](/zh/apis/douyin/videos/search/)按点赞排。

新 key 自带 $0.20 试用额度，够把上面的榜单拉很多遍。

## 用到的接口

- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/) `douyin.videos.trending`：$0.0025/次 · 每页约 9 条视频
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么找抖音某个品类的爆款视频？](https://okdata.online/zh/answers/douyin-category-viral-videos/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-04）：

- https://okdata.online/zh/tools/hot-search/douyin/videos-low-fan/

更新于 2026-12-04
