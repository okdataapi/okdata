网页版：https://okdata.online/zh/answers/douyin-category-viral-videos/

# 怎么找抖音某个品类的爆款视频？

> 按品类关键词搜抖音视频并按点赞排序，拿到点赞、评论、作者和发布时间，再看话题下的高赞视频和 24 小时视频榜。附猫砂品类的实跑结果和一次调用的费用。

**简短回答：**用品类词搜，按点赞排。okdata 的抖音视频搜索传 sort=most_liked，每页约 7 条，$0.022 一次，带点赞、评论、分享、收藏、作者和发布时间；再用视频里的话题 ID 查话题下的高赞视频，$0.0025 一页。我们搜「猫砂」，第一页最高的一条点赞 325 万，是一条带品牌话题的养猫日常，后面几条是测评和选购科普。

做品类、找达人、写脚本之前，最该先看的是：这个品类在抖音上什么样的视频火过。抖音 App 里搜索能筛「最多点赞」，但只能一条条刷，没法导出，也记不下来。

## 三种找法

| 找法 | 接口 | 价格 |
|---|---|---|
| 品类词搜索，按点赞排 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | $0.022 |
| 某个话题下的高赞视频（sort=popular） | [抖音话题视频](/zh/apis/douyin/hashtags/videos/list/) | $0.0025 |
| 最近 24 小时的视频榜：小号爆款、高点赞率、高完播、涨粉 | [抖音视频榜](/zh/apis/douyin/videos/trending/) | $0.0025 |

搜索的 `sort` 可选 relevance（综合）、latest（最新）、most_liked（最多点赞）。话题 ID 在视频的话题标签里，或者 `douyin.com/hashtag/` 后面那串数字。抖音不公开播放量，所以排序和比较用点赞、评论、收藏。

## 实跑：猫砂

2026 年 11 月 29 日搜「猫砂」，按点赞排，一次调用 $0.02：

| 视频 | 发布 | 点赞 | 评论 |
|---|---|---|---|
| 养猫日常，带猫砂品牌话题 | 2026-10-09 | 3,255,968 | 27,384 |
| 一款樱花白茶猫砂的种草 | 2026-03-19 | 130,720 | 1,645 |
| 铲猫砂的搞笑日常 | 2026-09-03 | 80,922 | 3,403 |
| 博主自测几款猫砂 | 2026-05-27 | 70,342 | 1,850 |
| 豆腐砂、矿砂、木薯砂怎么选 | 2025-10-27 | 41,491 | 3,184 |

第一名比第二名高出 20 多倍，是一条小猫日常，产品只在话题里出现。高赞的另外几类是测评和选购科普。想做这个品类，可以先照这几种形式拍。

## 每周一张爆款表

把几个品类词放进列表，每周按点赞搜一次，存成表格，看新进前排的是哪些视频、哪些作者。也可以通过 MCP 接进 Claude、扣子或 Dify，直接问「抖音上猫砂品类点赞最高的 10 条视频都是什么形式」。注册送试用额度。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音话题视频](https://okdata.online/zh/apis/douyin/hashtags/videos/list/) `douyin.hashtags.videos.list`：$0.0025/次 · 每页约 10 条视频
- [抖音视频榜](https://okdata.online/zh/apis/douyin/videos/trending/) `douyin.videos.trending`：$0.0025/次 · 每页约 9 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [有没有获取抖音热搜榜的 API？](https://okdata.online/zh/answers/douyin-hot-search-api/)
- [抖音低粉爆款怎么找？能批量导出吗？](https://okdata.online/zh/answers/douyin-low-fan-viral-videos/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/douyin/videos/search/

更新于 2026-11-29
