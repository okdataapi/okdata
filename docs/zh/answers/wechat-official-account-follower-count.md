网页版：https://okdata.online/zh/answers/wechat-official-account-follower-count/

# 怎么查一个公众号有多少粉丝？

> 微信不公开别人公众号的粉丝数。能查到的替代数据：粉丝估算值、头条平均阅读、发文频率，用接口怎么拿、怎么看。

**简短回答：**公众号的准确粉丝数只有号主自己在后台能看到。okdata 的公众号搜索会返回来自第三方数据库的粉丝估算值，加 view=full 还有头条平均阅读、平均点赞和每周发文数，按返回的账号数计费，每个 $0.064。粉丝数只当量级参考，头条阅读才是更可靠的信号。

媒介收到一个报价，对方说号上有 30 万粉丝。可微信里没有任何地方能核实这个数：粉丝数只在公众号自己的后台里，外人看不到。能核实的，是这个号公开的表现。[公众号搜索](/zh/apis/wechat_mp/accounts/search/)对每个匹配的号返回一个粉丝估算值；加上 `view=full`，还会给出头条文章的平均阅读和平均点赞，以及每周发几篇。

## 能拿到什么，可信度怎样

| 字段 | 是什么 | 怎么用 |
|---|---|---|
| `followers` | 第三方数据库的估算值，不是微信的官方数字，`ext.followers_note` 里写明了 | 只看量级：一万、十万还是百万 |
| `ext.avg_top_read` | 最近头条文章的平均阅读 | 公开数据里最能说明触达的指标 |
| `ext.avg_top_likes` | 这些头条的平均点赞 | 和阅读放一起看互动 |
| `ext.articles_per_week` | 每周发文数 | 号还活跃吗 |
| `ext.last_published_at` | 最后一次发文时间 | 是不是已经停更 |
| `ext.owner` | 登记的主体（有的话） | 你实际在跟谁打交道 |

广告主买的是头条阅读，所以它比粉丝数重要。号称 30 万粉丝、头条平均阅读只有 2,000 的号，要么粉丝数有水分，要么读者早就流失了。

## 查一个号

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=公众号的完整名称" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=id,name,followers,ext.avg_top_read,ext.avg_top_likes,ext.articles_per_week,ext.owner"
```

## 费用

搜索按返回的账号数计费：每个 $0.064，单次最多 $0.64。用完整名称搜，通常只返回一两个号。想用真实文章核对平均值，先调一次[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)列出最近 10 篇，$0.022。列表里一般不带阅读数，要看的文章再逐篇调[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)，每篇 $0.035；拿来和 `ext.avg_top_read` 对比的，应该是其中的头条。

| 核查内容 | 调用 | 最多花费 |
|---|---|---|
| 1 个号，估算值和平均数据 | 搜索 1 次 | $0.64 |
| 再加最近 30 篇的阅读 | 搜索 1 次 + 历史文章 3 次 + 互动数据 30 次 | $1.756 |

## 要注意

- 估算值只是近似，有的号没有数据就是 null。千万别把它当真实粉丝数报给客户。
- 简介、认证信息和发文总数不在搜索结果里，这几个字段是 null，`meta.unavailable` 会列出来。
- 有的号发得少，单篇阅读却很高。看单篇阅读，别看发文量。

## 有条件的话，这些来源更准

号主可以从后台导出真实粉丝数和增长趋势，投放前请对方截图是行业惯例，不花钱。微信官方的公众号广告互选平台，对入驻的号展示后台核验过的数据。做公众号排行的会员制数据平台也会给出自己的估算。一长串名单要快速过第一遍时，用接口最省事，具体思路见[达人发现](/zh/solutions/creator-discovery/)。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.022/次 · 每页约 10 篇文章
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.035/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [想在公众号投放广告，怎么找到某个领域的号？](https://okdata.online/zh/answers/find-wechat-official-accounts-by-topic/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss 授权老过期要重新扫码，怎么让公众号订阅一直跑下去？](https://okdata.online/zh/answers/wechat-mp-login-expired-keep-feed-running/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.woshipm.com/marketing/3252699.html

更新于 2026-11-12
