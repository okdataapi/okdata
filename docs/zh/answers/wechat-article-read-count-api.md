网页版：https://okdata.online/zh/answers/wechat-article-read-count-api/

# 公众号文章的阅读数和点赞数，有接口能拿吗？

> 公众号文章阅读数怎么用接口拿：微信官方数据统计接口和第三方接口各能拿到什么，哪个接口带阅读和点赞、快照怎么理解、费用和代码。

**简短回答：**有，按篇查。有文章链接，用 okdata 的公众号文章互动数据接口查，一篇 $0.045，返回阅读、点赞、在看、分享、收藏和评论数。公众号历史文章接口列出一个号的文章，带标题、链接和发布时间，每次 10 篇、$0.028，但列表里一般不带阅读和点赞，所以一个号最近 30 篇连数字一起要 3 次列表加 30 次互动数据，$1.434。文章详情接口只给正文，不带数字。想要账号层面的基准，公众号搜索加 view=full 会给出头条平均阅读和点赞。自己的号用微信官方的数据统计接口，数字更全，但它只能查自己管理的号，第二天才出数。

花钱在一个公众号上投放之前，总想先看看它最近 30 篇的真实表现。以前拿阅读数和点赞数，得在手机上抓包取 `key` 和 `appmsg_token`，过不了一个小时就失效。现在这些数字按篇查：[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)传一篇文章的链接，返回这篇的各项数字。链接从[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)里来，每次 10 篇，但列表里一般不带阅读和点赞。

## 官方接口和第三方接口，各能拿到什么

| | 微信官方数据统计接口 | 第三方接口（okdata） |
|---|---|---|
| 能查谁的号 | 只能查自己管理的号；第三方平台要号主授权才能代查 | 任意公开文章，有链接就行 |
| 门槛 | 认证的公众号开发者，用这个号自己的 access_token；新的「获取发表内容发表详细数据」只给企业主体已认证的号 | 一个 API key，不用号主配合 |
| 数字 | 阅读、分享、在看、点赞、评论、收藏，还有完读率、平均阅读时长和阅读来源 | 此刻的阅读、点赞、在看、分享、收藏和评论；阅读过 10 万只显示 10万+ |
| 什么时候有 | 第二天（官方文档写的是每天上午 8 点后查前一天的数据），每次查 1 天，每篇统计到发表后 30 天 | 调用时的快照 |
| 费用 | 免费 | 一篇 $0.045 |

自己的号用官方接口，数字最全、最准，也不花钱。要看别人的号，比如投放前评估、和竞品对比，官方接口查不到，只能请号主截图，或者用第三方接口按篇查。

## 数字在哪，不在哪

| 想要 | 接口 | 字段 |
|---|---|---|
| 某一篇此刻的阅读、点赞、在看、分享、收藏、评论 | [公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/) | `metrics.*`，在看是 `ext.recommends`（要加 `view=full`） |
| 一个号发过的文章：链接、标题、日期、头条位置 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/) | `url`、`title`、`published_at`、`ext.position`；`metrics.views`、`metrics.likes` 一般是 null |
| 一个号的头条平均水平 | [公众号搜索](/zh/apis/wechat_mp/accounts/search/)加 `view=full` | `ext.avg_top_read`、`ext.avg_top_likes` |
| 某一篇的全文 | [公众号文章详情](/zh/apis/wechat_mp/articles/get/) | 不带数字，阅读和点赞都是 null |

所以要看一个号的表现，分两步：先翻历史文章拿链接，再对想看数字的每一篇调一次互动数据。钱主要花在第二步，因为一篇就是一次调用。看哪些篇要有取舍：广告主买的是头条（`ext.position` 为 1），横向比较本来也是头条对头条，只查头条，调用量能降到一小部分。只要个大概的话，公众号搜索给的平均值一个号一个数，不用逐篇查。

## 费用

| 任务 | 调用 | 费用 |
|---|---|---|
| 查一篇 | 互动数据 1 | $0.045 |
| 一个号最近 30 篇 | 列表 3 + 互动数据 30 | $1.434 |
| 20 个备选号，各看最近 30 篇 | 列表 60 + 互动数据 600 | $28.68 |
| 同样 20 个号，只看其中的头条（每号约 10 篇） | 列表 60 + 互动数据 200 | $10.68 |

## 拉数据

```bash
# 1. 拿链接，每次 10 篇，带头条位置
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=gh_363b924965e9" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=title,url,published_at,ext.position"

# 2. 按链接查一篇的数字
curl -G "https://api.okdata.online/v1/wechat_mp/metrics/article" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667044935&idx=1&sn=05212d520417484f4402bdad73f527ec" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=metrics.views,metrics.likes,metrics.shares,metrics.comments,ext.recommends"
```

`ext.position` 区分头条（1）和次条。头条跟头条比，次条天生只分到一小部分阅读，混在一起比没有意义。

## 怎么看这些数字

- **它们是快照。** 文章发出后阅读数还会涨好几天。比较时选发布时长差不多的文章，或者在每个数字旁边记下抓取时间。
- **列表里的 null 不是 0。** 历史文章列表里的 `metrics.views` 和 `metrics.likes` 一般是 null，`meta.unavailable` 会写明。数字以互动数据接口为准。
- **10万+。** 微信把超过 10 万的阅读显示成“10万+”，这样的文章返回的阅读是 100001；加 `view=full` 时 `ext.reads_capped` 为 true。
- **只有公开文章。** 删掉的文章连同数据一起消失。

## 其他途径

别人的号，投放前请号主提供后台截图是行业惯例，截图里还有接口看不到的数据。要长期看多个号的表现，可以参考[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [想在公众号投放广告，怎么找到某个领域的号？](https://okdata.online/zh/answers/find-wechat-official-accounts-by-topic/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss 授权老过期要重新扫码，怎么让公众号订阅一直跑下去？](https://okdata.online/zh/answers/wechat-mp-login-expired-keep-feed-running/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

- [微信开放文档：数据统计接口介绍](https://developers.weixin.qq.com/doc/subscription/guide/product/analysis_data/analysis_data.html) (读取于 2026-12-15)
- [微信开放文档：获取发表内容发表详细数据](https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotaldetail) (读取于 2026-12-15)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/rachelos/we-mp-rss/issues/239
- https://github.com/wnma3mz/wechat_articles_spider/issues/29
- https://v2ex.com/t/447007

更新于 2026-12-22
