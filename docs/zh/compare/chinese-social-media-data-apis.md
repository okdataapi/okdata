网页版：https://okdata.online/zh/compare/chinese-social-media-data-apis/

# 国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测

> 抖音、小红书、公众号、视频号、微博、B站、快手、知乎、头条：选国内社媒数据 API 之前要看的五件事，加上同一个关键词在九个平台的实测结果。

国内社交媒体没有统一的官方数据 API：抖音、小红书、公众号、视频号、微博的开放平台只服务自己的商家、广告主和授权用户。别人账号的公开内容、评论和达人数据，要么自己维护爬虫，要么用第三方数据 API。挑第三方 API 主要看四点：要用的平台覆盖得够不够深，结果里有没有互动数据，能不能按最新排序，要不要平台账号。okdata 社媒数据 API 用一个 API Key 读 49 个国内平台，不用任何平台账号，每次调用 $0.00033 起。2026 年 12 月 25 日我们在九个平台各搜一次「咖啡」，加上两次按最新重搜和一次公众号阅读数，按标价一共 $0.3115。

更新于 2026-12-25 · 其他方案核对于 2026-11-12

做品牌舆情的、代理商、做研究的、给 AI Agent 接数据的，问的其实是同一件事：抖音、小红书、公众号、微博的数据用哪个 API 拿，最好还不用自己的平台账号。这一页按做法分类比较，不点名具体产品。先看各平台官方接口能读到什么，再看挑第三方 API 要核对的五件事，最后是 2026 年 12 月 25 日用 okdata 在九个平台搜同一个词的结果。

## 官方接口能拿到什么

国内几个大平台都有开放平台，但都是给自家合作方用的。下表根据各平台自己的文档整理，读取日期 2026-11-12，链接见文末资料来源。

| 平台 | 官方接口能读什么 | 别人账号的公开内容 |
|---|---|---|
| 抖音 | 授权用户自己的资料、作品和粉丝数据；开通「抖音视频搜索」能力后可以按关键词搜视频，只返回标题、封面、作者和点赞数 | 只有这四个字段的搜索；OpenAPI 列表里已经没有视频列表和评论列表接口 |
| 小红书 | 电商开放平台：店铺的商品、订单、售后、库存、物流和财务；营销开放平台：广告主自己的投放报表和合作笔记数据，蒲公英应用要求近一年消耗 500 万元 | 没有笔记搜索，也没有评论 |
| 公众号 | 调用方公众号自己已发布的文章，要用它的 AppID 和 AppSecret，从白名单 IP 调用 | 无 |
| 视频号 | 视频号小店、本地生活和视频号助手接口，读的是你自己账号的数据 | 无 |
| 微博 | 通过 OAuth 读授权用户的资料、微博和首页时间线、单条微博的评论，外加几个写操作 | 标准接口里没有关键词搜索；高级接口 `search/topics` 只搜 #话题# 里的微博，只返回最新 200 条 |

数据是你自己账号、店铺或广告的，先用官方接口。要别人的公开内容，就只能在自建爬虫和第三方数据 API 之间选。

## 选之前看五件事

**要用的平台覆盖得够不够深。**「支持小红书」可能只是笔记搜索，也可能包括评论和回复、博主的全部笔记、蒲公英的达人信息。先把业务要用的调用列出来（做品牌监测一般是搜索、评论和博主作品），再逐个平台核对。

**结果里有没有互动数据。** 下面的实测里，公众号文章搜索和视频号视频搜索的结果都不带互动数，头条搜索只有评论数。公众号的阅读数要对每篇文章再调一次：[文章数据接口](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) 给其中一篇返回了 61 次阅读、2 次分享，每次 $0.045。做预算时把这部分算进去。

**新不新，按什么排。** 默认排序很少按时间。抖音默认返回 7 条视频，最新一条是 2026 年 8 月 18 日的；加上 `sort=latest`，7 条全是前一天发的。快手默认 8 条，从 2025 年 4 月到 2026 年 8 月；按最新排是 10 条，最新一条只隔了两个小时左右。微博默认结果的第一条，发布时间离调用只有 2 秒。做监测的话，要确认 API 能用平台自己的排序和时间筛选。

**要不要登录，账号有没有风险。** 自建爬虫一般要拿自己的账号扫码或贴 Cookie。小红书读得多了会返回 [461](https://okdata.online/zh/answers/xiaohongshu-461-status-code/) 之类的风控错误，账号也可能被限制（[会不会封号](https://okdata.online/zh/answers/xiaohongshu-scraping-account-ban-risk/)）。也要问清楚第三方 API 有没有哪个接口要你的 Cookie。

**语言、付款和 AI 接入。** 海外团队要英文文档，还要不用国内银行卡就能付款；国内团队要支付宝或微信支付。打算让 AI Agent 调用的话，看有没有 MCP 服务器，Agent 能不能在花钱之前先看到价格。

## 同一个词，九个平台

2026 年 12 月 25 日北京时间 16:38 到 16:44，我们用默认设置在每个平台搜了一次「咖啡」，再给抖音和快手加上 `sort=latest` 各搜一次。

| 平台 | 接口 | 第一页条数 | 结果里的互动数 | 最新一条 | 这一页的价格 |
|---|---|---|---|---|---|
| 抖音 | [视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) | 7 | 点赞、评论、分享、收藏 | 2026-08-18；按最新排是 12-24 | $0.022 |
| 小红书 | [笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) | 20 | 点赞、评论、分享、收藏 | 2026-12-22 | $0.045 |
| 公众号 | [文章搜索](https://okdata.online/zh/apis/wechat_mp/articles/search/) | 20 | 无 | 2026-05-03 | $0.009 |
| 视频号 | [视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) | 10 | 无 | 2026-12-24 | $0.095 |
| B站 | [视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) | 20 | 播放、点赞、评论、收藏 | 2026-12-25 | $0.0025 |
| 微博 | [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) | 8 | 点赞、评论、转发 | 2026-12-25，调用前 2 秒 | $0.0025 |
| 快手 | [视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) | 8；按最新排 10 | 播放、点赞、评论、分享、收藏、转发 | 2026-08-17；按最新排是 12-25 | $0.022 |
| 知乎 | [内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/) | 15，其中 12 条带日期 | 赞同、评论、收藏 | 2026-12-25，调用前 11 分钟 | $0.0025 |
| 头条 | [文章搜索](https://okdata.online/zh/apis/toutiao/posts/search/) | 9 | 评论 | 2026-12-25 | $0.022 |

九次默认搜索按标价合计 $0.2225，算上重搜和阅读数，十二次调用一共 $0.3115。对选型有用的几点：

- 每页条数不一样，比价要按每条结果算，不能只看每次调用。抖音搜索一页 7 条，B站一页 20 条。
- 互动数也不一样。公众号的阅读数要另外调接口，头条搜索只有评论数。
- 抖音和快手的默认排序会把新内容压下去，按天追一个话题时记得传 `sort=latest`。

九个平台返回的结构是一样的：一组帖子，每条都有 `text`、`author`、`published_at` 和 `metrics`，所以一个循环就能全读完，代码在下面的「怎么试」里。

## 几种做法并排看

| 做法 | 别人账号的公开数据 | 平台登录 | AI 和 MCP | 怎么付费 |
|---|---|---|---|---|
| 平台官方开放平台 | 很少，见第一张表 | 应用审核、企业资质或每个用户的 OAuth 授权 | 所读文档里没有提到 | 各平台不同，一般要先申请 |
| 自己跑开源爬虫 | 项目支持什么就有什么，平台一改版就要修 | 一般要自己的账号扫码或贴 Cookie | 看项目 | 代码免费，服务器、代理和账号自己出 |
| 通用爬虫平台和 Actor 市场 | 看每个爬虫 | 留意爬虫要不要你的 Cookie | 看服务商文档 | 按结果或按次运行计费，看定价页 |
| 其他按次付费的国内数据 API | 对比接口清单，公众号和达人数据差别最大 | 一般是 API Key | 看服务商文档 | 多为人民币余额，看最低充值和币种 |
| okdata | 146 个平台 1408 个接口，其中国内平台 49 个：搜索、评论、主页、博主作品、星图和蒲公英达人信息 | 不需要，一个 API Key | 托管 MCP 服务器 `https://api.okdata.online/mcp`，`find` 和 `describe` 免费 | 美元余额，新注册的账户一般自带 $0.20 试用额度，$15 起充，可用银行卡、支付宝、微信支付 |

## okdata 不一样的地方

- **所有平台一个结构。** 抖音视频、小红书笔记、微博都按帖子返回，带 `text`、`author`、`published_at` 和 `metrics`。上面的实测就是一个循环、一套解析。
- **平台自己的筛选都能用。** 平台有的排序和时间筛选直接透传：[抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) 的 `sort=latest`，[小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) 的一天、一周、半年，[B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) 的起止日期。
- **除了内容还有达人。**[星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) 和 [蒲公英博主搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) 返回粉丝数、互动和阅读中位数，以及达人的报价（元）。
- **不用你的账号。** 不扫码、不贴 Cookie，也不要国内手机号。
- **调用前就知道价格。** 每个接口页都标了价格，MCP 的 `describe` 工具免费告诉 Agent 一次调用要多少钱。

## 什么情况下不该用 okdata

- **要发帖、回复或发私信。**okdata 只读公开数据，这类操作用平台自己的工具。
- **要你自己账号的私有数据**，比如公众号每天的粉丝增减、自己抖音作品的观众画像。这些用官方接口，拿你自己的授权去取。
- **你在开店。** 订单、库存和售后在各平台的电商开放平台里。
- **要私密内容。** 聊天、群、朋友圈和粉丝列表都不是公开数据，任何 API 都不该去读。
- **量非常大，又有工程师长期维护。** 可以先看 [自建爬虫和 API 的成本对比](https://okdata.online/zh/answers/self-hosted-scraper-vs-api-cost/) 和 [自己爬还是用按次付费 API](https://okdata.online/zh/compare/scraping-vs-data-api/)。

单个平台的对比见 [抖音](https://okdata.online/zh/compare/douyin-data-apis/)、[小红书](https://okdata.online/zh/compare/xiaohongshu-data-apis/)、[公众号](https://okdata.online/zh/compare/wechat-official-account-data-apis/)；给 Agent 用的见 [小红书、抖音、公众号 MCP 服务器](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)。

## 怎么试

新注册的账户一般自带 $0.20 试用额度，[快速开始](https://okdata.online/zh/docs/quickstart/) 会带你跑通第一个请求。下面就是实测用的循环，路径用的是 API 里的写法：

```python
import os

import requests

KEY = os.environ["OKDATA_API_KEY"]
SEARCHES = {
    "抖音": "/v1/douyin/search/videos",
    "小红书": "/v1/xiaohongshu/search/notes",
    "公众号": "/v1/wechat_mp/search/articles",
    "视频号": "/v1/wechat_channels/search/videos",
    "B站": "/v1/bilibili/search/videos",
    "微博": "/v1/weibo/search/posts",
    "快手": "/v1/kuaishou/search/videos",
    "知乎": "/v1/zhihu/search/posts",
    "头条": "/v1/toutiao/search/posts",
}

for platform, path in SEARCHES.items():
    r = requests.get("https://api.okdata.online" + path, params={"query": "咖啡"},
                     headers={"Authorization": f"Bearer {KEY}"}, timeout=60)
    r.raise_for_status()
    items = r.json()["data"]["items"]
    dates = [i["published_at"] for i in items if i.get("published_at")]
    counts = sorted({k for i in items
                     for k, v in (i.get("metrics") or {}).items() if v is not None})
    newest = max(dates, default="-")[:10]
    shown = ", ".join(counts) or "无"
    print(f"{platform}：{len(items)} 条，最新 {newest}，互动字段：{shown}")
```

2026 年 12 月 25 日的输出：

```text
抖音：7 条，最新 2026-08-18，互动字段：comments, favorites, likes, shares
小红书：20 条，最新 2026-12-22，互动字段：comments, favorites, likes, shares
公众号：20 条，最新 2026-05-03，互动字段：无
视频号：10 条，最新 2026-12-24，互动字段：无
B站：20 条，最新 2026-12-25，互动字段：comments, favorites, likes, views
微博：8 条，最新 2026-12-25，互动字段：comments, likes, reposts
快手：8 条，最新 2026-08-17，互动字段：comments, favorites, likes, reposts, shares, views
知乎：15 条，最新 2026-12-25，互动字段：comments, favorites, likes
头条：9 条，最新 2026-12-25，互动字段：comments
```

想让 AI Agent 来做，把 [MCP 服务器](https://okdata.online/zh/mcp/) 加到 Claude、Cursor 或 ChatGPT 里，让它开工前先报价。

## 常见问题

### 有没有一个官方 API 能拿所有国内社媒数据？

没有。抖音、小红书、微信、微博各有自己的开放平台，服务的是自家商家、广告主和授权用户。这次核对的官方文档里，没有一个提供别人账号的帖子和评论。

### 在海外能拿到这些数据吗？有英文的吗？

可以。字段名、文档和错误信息都是英文，帖子内容本身还是中文，可以用银行卡按美元付款。详见 [英文的国内社媒数据 API](https://okdata.online/zh/answers/chinese-social-media-api-english/)。

### 需要国内手机号或平台账号吗？

不需要。每次调用就是一个带 okdata key 的 HTTPS 请求。

### 搜索结果有多新？

每个返回都带 `meta.fetched_at`，也就是读取时间。上面的实测里，微博最新一条比返回早 2 秒，知乎最新一条早 11 分钟。平台支持按最新排序的，传 `sort=latest`。

### 扣子、Dify、Claude、Cursor 里能用吗？

能。Claude 和 Cursor 用 MCP 连 `https://api.okdata.online/mcp`，在 `Authorization` 请求头里带上 key；Dify 插件市场里有 okdata 插件，扣子可以用同样的 HTTP 接口建插件。[扣子或 Dify 接入抖音、小红书数据](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/) 两种都讲了。

## 提到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.search.videos`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`：$0.045/次 · 每页约 20 篇笔记
- [公众号文章库检索](https://okdata.online/zh/apis/wechat_mp/articles/search/) `wechat_mp.search.articles`：$0.009/次 · 每页约 20 篇文章
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.metrics.article`：$0.045/次
- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.search.videos`：$0.095/次 · 每页约 10 条视频
- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.search.videos`：$0.0025/次 · 每页约 20 条视频
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.search.posts`：$0.0025/次 · 每页约 10 条帖子
- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) `kuaishou.search.videos`：$0.022/次 · 每页约 10 条视频
- [知乎内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/) `zhihu.search.posts`：$0.0025/次 · 每页约 20 条帖子
- [今日头条搜索](https://okdata.online/zh/apis/toutiao/posts/search/) `toutiao.search.posts`：$0.022/次 · 每页约 10 条帖子

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)

## 资料来源

- [抖音开放平台：OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (读取于 2026-11-12)
- [抖音开放平台 OpenAPI：抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-11-12)
- [小红书电商开放平台：API 文档](https://open.xiaohongshu.com/document/api) (读取于 2026-11-12)
- [小红书营销开放平台：接入说明（聚光、蒲公英）](https://ad-market.xiaohongshu.com/docs-center?bizType=943&articleId=4437) (读取于 2026-11-12)
- [微信公众号接口：获取已发布的消息列表](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (读取于 2026-11-12)
- [微信开放文档：视频号介绍与接口索引](https://developers.weixin.qq.com/doc/channels/) (读取于 2026-11-12)
- [微博开放平台：微博API（接口列表）](https://open.weibo.com/wiki/%E5%BE%AE%E5%8D%9AAPI) (读取于 2026-11-12)
- [微博开放平台：2/search/topics](https://open.weibo.com/wiki/2/search/topics) (读取于 2026-11-12)

## 其他对比

- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [抖音评论采集用什么？官方接口、第三方 API、开源爬虫、采集工具 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-comment-scraping/)
- [抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-data-apis/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
