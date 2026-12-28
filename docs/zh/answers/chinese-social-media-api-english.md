网页版：https://okdata.online/zh/answers/chinese-social-media-api-english/

# 海外团队要抖音、微博、B 站三家的数据，有英文接口吗？

> 给海外总部或海外客户做中国社媒周报：一个 key 在海外服务器上搜抖音、微博、B 站，三家返回同一种 JSON，字段名和文档是英文，内容保留中文交给模型翻译。附「宜家」实测。

**简短回答：**有：okdata在海外服务器上用同一个 key 就能搜抖音、微博、B 站，三家返回同一种 JSON，字段名、文档和报错信息都是英文；标题和正文保留网友写的中文，交给模型翻成英文。一个关键词三个平台各搜一页共 $0.027，实测拿到抖音 10 条视频、微博 10 条、B 站 20 条视频。

海外品牌的中国区同事，常被总部要一份英文周报：上周抖音、微博、B 站上大家在聊我们什么。自己刷三个 App、截图、翻译，一两周还顶得住。总部真正想要的是能每周自动复跑的数据，最好让他们放在海外服务器上的系统或智能体自己去取，而写程序的工程师不看中文。做出海服务的团队接到海外客户的同类需求，也是这个难处。

难的不是翻译，是拿数据：三家各有门槛，返回的字段也各不一样。okdata把三家的搜索做成同一种返回：`title`、`text`、`published_at`、`url`、`author`、`metrics`、`hashtags`，中文内容带 `lang: "zh"`。字段名、英文文档和报错信息都是英文，海外工程师自己就能写解析；内容是网友写的中文，原样返回，交给模型翻译。

## 官方渠道为什么走不通

- **抖音**：抖音开放平台面向用户授权的应用，只能看到登录并授权给你的账号的数据，看不到别的博主；关键词视频搜索还要单独申请权限。详见[抖音开放平台的官方 API 能拿到别人的视频和评论吗](/zh/answers/douyin-open-platform-api/)。
- **微博**：免费接口只返回授权用户自己的微博，关键词搜索在付费的商业数据 API 里，要企业申请。详见[2026 年微博还有能读微博内容的开放 API 吗](/zh/answers/weibo-official-api-2026/)。
- **B 站**：脚本常用的网页接口，对服务器会报风控错误（-412）、要签名参数，最有名的社区接口文档 2026 年 1 月已经归档。详见[B 站搜索接口老是返回 -412 怎么办](/zh/answers/bilibili-search-api-412-error/)。

小红书和微信官方接口的情况，以及同一个关键词在九个平台的对比，见[国内社交媒体数据 API 怎么选](/zh/compare/chinese-social-media-data-apis/)。

## 三家各拿什么

| 平台 | 每条返回 | 接口 | 价格 |
|---|---|---|---|
| 抖音 | 短视频：标题、话题、点赞、评论、分享、收藏 | [视频搜索](/zh/apis/douyin/videos/search/) | 每页 $0.022 |
| 微博 | 微博：正文、图片、点赞、评论、转发 | [微博搜索](/zh/apis/weibo/posts/search/) | 每页 $0.0025 |
| B 站 | 视频：标题、播放、点赞、评论、收藏 | [视频搜索](/zh/apis/bilibili/videos/search/) | 每页 $0.0025 |

三个搜索都用 `query` 和 `sort` 两个参数，`sort=latest` 三家都支持，按最新排。评论分别用[抖音评论](/zh/apis/douyin/videos/comments/list/)、[微博评论](/zh/apis/weibo/posts/comments/list/)和[B 站评论](/zh/apis/bilibili/videos/comments/list/)。抖音搜索结果不带播放量（`metrics.views` 为 null），重点视频用[播放量接口](/zh/apis/douyin/videos/metrics/)单独查，每条 $0.0025。

## 实测：「宜家」三家各搜一页

12 月 15 日上午 11:38（北京时间），我们用「宜家」在三个平台各搜一页，排序用默认：抖音和 B 站按综合，微博按热门。三次调用拿到 40 条。

| 平台 | 条数 | 近 30 天发的 | 最早一条 |
|---|---|---|---|
| 抖音 | 10 条视频 | 5 | 2025 年 6 月 |
| 微博 | 10 条 | 3 | 2026 年 5 月 |
| B 站 | 20 条视频 | 8 | 2018 年 10 月 |

- **抖音上是逛店攻略。** 4 条在讲买什么、不买什么，从「宜家值得买的东西」（51.5 万赞）到「宜家"大件家具"为什么不值得买？」（6794 赞、4746 收藏）。2 条教人在店里怎么拍照，2 条带了圣诞话题。
- **微博上是新闻。** 近一周的 3 条都在说小猴 Punch：日本一家动物园的小猕猴，抱着宜家红毛猩猩玩偶走红，那几天传出离世的消息。排第一的那条转的是宜家菲律宾账号的悼念图文。品牌方自己想不到去搜这件事，按品牌词扫一遍就撞见了。
- **B 站的老视频一直有人看。** 排在前面的还有 2023 年的攻略，「如果你一定要买宜家的话，建议看看这个视频！」92 万播放、1528 条评论；去年 12 月那条「宜家118元圣诞自助 为啥每年都爆满」119 万播放，眼下又到 12 月了。最新的一条分析是 12 月 13 日发的「宜家的1块钱甜筒留得住人，留不住钱：大店在中国怎么不灵了？」，读取时 612 播放，值得一周后再看一次。

默认排序偏向热门，新旧混在一起。做周报就按最新排，比上次运行更早的丢掉。

## 交给模型写英文周报

把结果交给模型，提示词可以这样写："把标题和正文翻成英文，每条引用旁边保留中文原文，按好评、吐槽、新闻分组。"先筛再翻，用 `fields` 只要需要的字段，都能省 token。

搜索词要用中文。总部给的品牌名是 IKEA，中文帖子里写的是「宜家」；产品名、型号的中文叫法，也先让模型列出来再搜。

## 一个月多少钱

1. 每周一次，按最新排，搜品牌中文名和两个产品名，三个平台各一页。
2. 只留 `url`、`published_at`、`title` 或 `text`、`metrics`，比上次运行更早的丢掉。
3. 每个平台挑互动最高的 5 条，各读一页评论。
4. 全部交给模型，写成英文周报。

三个词、三个平台、每周一次，一个月 $0.324；评论再加 $0.15。同样的调用也能在 Claude、Cursor 等 MCP 客户端里通过 [okdata MCP 服务](/zh/mcp/)直接问："这周抖音、微博、B 站上大家怎么说宜家？用英文回答。"

单个平台的深入做法见[海外公司怎么拿到抖音数据](/zh/answers/douyin-data-outside-china-english/)和[海外团队怎么拿到 B 站数据](/zh/answers/bilibili-data-outside-china-english/)，每天盯住一个关键词的新微博见[怎么监控微博上提到我们品牌的新微博](/zh/answers/weibo-keyword-monitoring/)。新注册的账户一般自带 $0.20 试用额度，可以先跑一遍。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/) `weibo.posts.comments.list`：$0.0025/次 · 每页约 20 条评论
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/) `douyin.videos.metrics`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用](https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [社媒数据接口有什么频率限制？遇到 429 怎么处理？](https://okdata.online/zh/answers/social-data-api-rate-limits-429/)
- [写论文需要社媒数据，学生大概要准备多少预算？](https://okdata.online/zh/answers/social-media-data-budget-for-thesis/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-15）：

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search
- https://open.weibo.com/wiki/%E5%BE%AE%E5%8D%9AAPI
- https://github.com/SocialSisterYi/bilibili-API-collect

更新于 2026-12-15
