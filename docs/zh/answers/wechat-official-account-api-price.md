网页版：https://okdata.online/zh/answers/wechat-official-account-api-price/

# 公众号文章数据 API 多少钱？

> 公众号文章数据 API 多少钱：文章列表、阅读数、全文每次和每 1,000 篇的价格，对照微信官方接口免费但只给自己账号数据的限制，附常见任务算账示例。

**简短回答：**okdata 上公众号常用的是四个价：搜号每返回一个号 $0.064（单次最多 $0.64），历史文章每页 10 篇 $0.028，一篇的阅读、点赞等互动数据 $0.045，一篇全文 $0.022。列出 1,000 篇文章 $2.80；列表里一般不带阅读和点赞，逐篇查数字另加 $45.00，取全文另加 $22.00。微信官方接口不收费，但只返回你自己账号的文章，每次最多 20 篇。

按次付费，公众号的任务大多用到四种调用：找号、列文章、查单篇的阅读点赞、取全文。每种一个价，任何任务的账单就是这四项乘出来的和。没有月费。

## 四个价格

| 做什么 | 接口 | 价格 | 每 1,000 |
|---|---|---|---|
| 按名称或关键词找号 | [公众号搜索](/zh/apis/wechat_mp/accounts/search/) | 每返回一个号 $0.064，单次最多 $0.64 | 1,000 个号 $64.00 |
| 列出一个号的文章，每页 10 篇 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/) | 每页 $0.028 | 列出 1,000 篇 $2.80 |
| 一篇文章的阅读、点赞、在看、分享、收藏、评论 | [公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/) | 每篇 $0.045 | 1,000 篇 $45.00 |
| 一篇文章的全文 | [公众号文章详情](/zh/apis/wechat_mp/articles/get/) | 每篇 $0.022 | 1,000 篇 $22.00 |

文章列表里有标题、链接、摘要、发布时间，但一般不带阅读和点赞，这两个数要逐篇调互动数据。很多任务既用不着数字，也用不着全文。

## 1,000 篇文章：微信官方接口和 okdata 对比

| 要做的事 | 微信官方接口 | okdata 每次调用 | 每次返回条数（2026-12-18 实测） | okdata 每 1,000 篇 |
|---|---|---|---|---|
| 列出已发表的文章 | 免费，但只能拿自己账号的：每次 1–20 篇，新账号每天 100 次，订阅号须认证 | $0.028 | 10（标题、链接、发布时间） | $2.80 |
| 文章全文 | 只能拿自己的文章 | $0.022 | 1 | $22.00 |
| 阅读和点赞 | 只能查自己的文章，仅认证账号，每次只能查 1 天，数据从 2025-11-01 起 | $0.045 | 1 | $45.00 |

官方一列来自微信开放文档（2026-12-18 读取）：获取成功发布列表（`freepublish_batchget`）只返回调用账号自己的文章；2025 年 7 月起，个人主体账号和未认证的企业账号已被回收这个接口的调用权限。每个接口每天能调多少次，见[公众号接口额度](/zh/answers/wechat-mp-api-limits/)。我们这次拉的是一个大型新闻号，一页回来满满 10 篇。1,000 篇文章的列表加全文，合计 $24.80。

其他几类服务的计费方式不同：

| 服务类型 | 怎么计费 | 1,000 篇怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次列表请求返回一页 | 单次价格 ÷ 每页篇数 × 1,000，再加上逐篇取全文或阅读数的费用 | 列表里带不带阅读数，还是每篇要单独调 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用或篇数 | 月费 ÷ 额度能换到的篇数 × 1,000 | 用不满额度时，实际单价会更高 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 全文和阅读数是不是按另外的结果计费 |

## 常见任务算一算

| 任务 | 调用 | 费用 |
|---|---|---|
| 一个号最新 20 篇，含全文 | 搜索 1 + 列表 2 + 详情 20 | $1.136 |
| 10 个竞品每天查一次，连续 30 天，只看列表 | 列表 300 | $8.40 |
| 1,000 篇文章建知识库 | 列表 100 + 详情 1,000 | $24.80 |
| 20 个号各看最近 50 篇的阅读 | 列表 100 + 互动数据 1,000 | $47.80 |
| 同上，只看头条（按每号 15 篇算） | 列表 100 + 互动数据 300 | $16.30 |

第一行的搜索费用按返回满一页估算；用准确名称搜，返回的号通常更少，花得也更少。做比较时，阅读数是最花钱的部分：1,000 篇的数字要调 1,000 次，列出这 1,000 篇只要 100 次。只查每次推送的头条（`view=full` 时 `ext.position` 为 1），或者每个号只查最近 10 篇，通常就够判断了。

## 花钱之前先看价格

```bash
# 实时价目表，不需要 key
curl -s "https://okdata.online/prices.json"

# 每个响应都在 meta.billing.amount 里写明这次花了多少
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=gh_363b924965e9"
```

## 免费的查询

MCP 的 `find`、`describe` 工具和[价格表](/zh/pricing/)都不花钱，调用前可以先查好价格。新注册的账户一般自带 $0.20 试用额度；余额这么少的时候，搜号每页返回的账号会比满页少。充值支持支付宝、微信支付和银行卡。

## 和其他办法比

号是你自己的，微信官方接口免费，给的还更多，包括精确的数据统计。wewe-rss、we-mp-rss 这类自部署工具不收费，但要一直维持一个微信登录，坏了还得花时间修。公众号接口在整个目录里属于价格偏高的一档，B 站和微博的调用便宜得多，详见[价格页](/zh/pricing/)。长期监测的做法可以看[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [有没有能让 AI 读公众号文章的 MCP？](https://okdata.online/zh/answers/wechat-official-account-mcp-server/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

- [微信开放文档: 获取已发布的消息列表 (freepublish_batchget)](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (读取于 2026-12-18)
- [微信开放文档: 接口调用额度说明](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html) (读取于 2026-12-18)
- [微信开放文档: 获取发表内容每日阅读数据 (getarticleread)](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/FredWe/issue-blog/issues/100

更新于 2026-12-18
