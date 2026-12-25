网页版：https://okdata.online/zh/answers/tiktok-creative-center-top-ads-api/

# TikTok 创意中心的热门广告能用 API 拿吗？

> TikTok 没有为创意中心热门广告开放公共 API。怎么按关键词、国家和时间段把表现好的 TikTok 广告连同点赞和点击率拉成数据，以及费用。

**简短回答：**TikTok 没有公开的创意中心热门广告 API，官方用法是在 ads.tiktok.com 上浏览。okdata 可以按关键词、国家和近 7、30 或 180 天搜热门广告，每次返回 20 条，$0.0025，1000 条热门广告共 $0.125。

一个咖啡品牌的创意策略，每周一都要看一遍美国和英国市场上这个品类表现最好的 TikTok 广告，再给下一批 UGC 写 brief。在创意中心里，要设筛选、一条条点开、手抄点赞和点击率，一个市场大概一小时。换成数据，同样的复盘就是一段脚本，大家上班前一张排好序的表已经发到群里。

## TikTok 官方提供什么

- **创意中心热门广告**（ads.tiktok.com）免费使用，可以按地区、行业、投放目标、时间段和格式筛选，看到每条广告的点赞、点击率和预算档位；部分页面要用 TikTok for Business 账号登录。没有导出，也没有公开 API。
- **Commercial Content API** 是另一回事：通过 TikTok for Developers 申请，读的是广告库，记录在欧洲投放过的广告。它告诉你投了什么，不告诉你哪些效果好。

## 接口

[TikTok 创意中心热门广告](/zh/apis/tiktok/creative_center/ads/search/)：传 `query`、`country`（默认 US）、`window`（7、30 或 180 天，默认 30），`sort` 可选相关度或点赞数。每条广告返回视频、文案和品牌。加上 `view=full`，还会带点赞、点击率、预算档位、投放目标和行业。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 每周复盘：8 个关键词 × 2 个国家，各 1 页 | 16 | $0.04 |
| 同样的复盘做一个月（4 周） | 64 | $0.16 |
| 深挖：一个关键词，近 180 天，翻 5 页 | 5 | $0.0125 |

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/creative_center_ads" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=cold brew" \
  -d country=GB -d window=7 -d sort=likes -d view=full
```

要下一页，把 `page.next_cursor` 作为 `cursor` 传回去。每页单独计费，请求到了平台的失败调用也计费。

## 用之前要知道

- **这里只有精选。** 热门广告是 TikTok 挑出来的表现好的广告。某个品牌不在里面，不代表它没在大量投放。想看一个品牌在欧洲投过的全部广告，用 [TikTok 广告库搜索](/zh/apis/tiktok/ads/search/)。
- **没有投放日期。** 创意中心不显示广告何时开始、何时结束，所以 `first_shown_at` 和 `last_shown_at` 为 null，并写在 `meta.unavailable` 里。
- **点击率和预算档位当信号看。** 这是创意中心自己给的数，适合拿来给素材之间排序，不适合拿来做投放预算。
- **想留的视频及时下载。** 视频链接指向 TikTok 的服务器，可能过期，当天采集当天存。
- **只有公开数据。** 读不到你自己广告账户里的东西。

## 其他做法

想用 TikTok 的全部筛选条件随手浏览，创意中心本身免费又好用。要看竞品在欧洲投放的完整记录，去广告库；符合条件的话也可以申请 Commercial Content API。付费的广告情报工具会补上花费估算和更长的历史。复盘每周都要做、要进看板，或者让 Agent 帮你从热门广告里挑开头和卖点写 brief，这时候接口更合适。更多见[广告情报](/zh/solutions/ad-intelligence/)和[内容研究](/zh/solutions/content-research/)。

## 用到的接口

- [TikTok 创意中心热门广告](https://okdata.online/zh/apis/tiktok/creative_center/ads/search/) `tiktok.creative_center.ads.search`：$0.0025/次 · 每页约 20 条广告

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [广告搜索接口](https://okdata.online/zh/roles/ads-search/)
- [TikTok 趋势话题榜：今日榜单](https://okdata.online/zh/tools/hot-search/tiktok/hashtags/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/hopehamster/3rd-eye-medusa/issues/99
- https://github.com/Russell-Newton/TikTokPy/issues/85

更新于 2026-11-12
