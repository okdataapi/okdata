网页版：https://okdata.online/zh/answers/wechat-headline-vs-secondary-article-reads/

# 公众号次条、第三条以后的文章，阅读比头条少多少？（2026 实测）

> 拿 36氪 11 月 27 日三次推送的每一条阅读数实测：阅读从第几条开始断崖、投放报价和竞品对比该怎么看，以及怎么用接口量任何一个号。

**简短回答：**少很多，断崖主要在第 2 条之后。2026 年 11 月 27 日 36氪的三次推送，头条都是 9.4 万到 10万+，第 2 条 2.6 万到 6.7 万，第 4 条只有 1400 到 3300，是头条的三十分之一到六十七分之一。量任何一个号：用[okdata 的公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)拿到文章链接，再用[文章互动数据](/zh/apis/wechat_mp/articles/metrics/)逐篇取阅读，一次推送 5 篇约 $0.253。

找公众号投放，对方报价常常只给一个“头条均阅读”。可如果你买的是次条、三条，甚至更靠后的位置，这个数字能打几折？看竞品号也一样：把各个位置的文章混在一起算平均，会把一个号看得比它的头条实力弱很多。

与其凭感觉，不如拿一个大号实际量一次。

## 实测：36氪 11 月 27 日的三次推送

11 月 28 日，我们用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)拉了 36氪最近的文章，再用[文章互动数据](/zh/apis/wechat_mp/articles/metrics/)把 27 日三次推送的每一篇都查了一遍阅读、点赞、分享。时间是北京时间，取数时离推送过去了 12 到 28 小时。

| 位置 | 早 8 点那次 | 下午 4 点那次 | 晚 10 点半那次 |
|---|---|---|---|
| 头条 | 94,493 | 10万+ | 10万+ |
| 第 2 条 | 26,046 | 66,678 | 49,454 |
| 第 3 条 | 1,460 | 2,415 | 35,488 |
| 第 4 条 | 3,261 | 1,408 | 1,489 |
| 第 5 条 | — | — | 1,526 |

几个发现：

- **断崖在第 2 条之后，偶尔在第 3 条之后。** 三次推送都是头条和第 2 条撑着。第 3 条只有一次撑住（三一集团矿山机器人那篇，35,488），另外两次掉到 1460 和 2415。
- **第 4 条往后，不管写什么都在同一个水平。** 排在第 4、5 条的 4 篇，阅读都在 1408 到 3261 之间。晚上那次把《马斯克，送出1200亿》放在第 4 条，标题够抓人，阅读 1489，头条是 10万+。
- **分享数跟着位置走。** 头条分享 600 到 1343 次，第 4 条只有 20 到 77 次。
- **10万+ 是下限。** 公众号阅读过 10 万只显示 10万+，接口返回 100001，所以头条和第 4 条的真实差距至少 67 倍。

一个号一天的数据不能当定律，但拿头条数据给次条报价之前，值得先这样核一下。

## 怎么量任何一个号

```bash
# 1. 最近的文章和链接（位置就是链接里的 idx=）
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=wow36kr"

# 2. 一篇文章的阅读、点赞、分享
curl -G "https://api.okdata.online/v1/wechat_mp/metrics/article" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=...&mid=...&idx=4&sn=..."
```

按发布时间把文章分成一次次推送，再按 `idx` 分位置，同位置之间比。想看它每次拿什么当头条，[文章详情](/zh/apis/wechat_mp/articles/get/)按链接返回正文。开源脚本 [wechat-article-export](https://github.com/okdataapi/wechat-article-export) 把这些串好了，导出 Markdown，外加一张带阅读数的 CSV。

在 Claude、Cursor 等支持 MCP 的工具里接上 [okdata 的 MCP 服务](/zh/mcp/)，可以直接问：“36氪最近 5 次推送，每个位置的平均阅读是多少？”

## 要注意的地方

- **阅读数是快照。** 发出去之后几天里还会涨，比较时挑发布时间差不多的。
- **大号小号不一样。** 小号可能一次只发一篇，或者各位置差得没这么多。要投哪个号，就量哪个号。
- **对比账号用头条。** 混着位置算平均会低估一个号；头条比头条更公平。

## 花多少钱

量一次推送 5 篇：$0.253。一个号最近 10 次推送、约 40 篇：$1.856。新注册的账户一般自带 $0.20 试用额度，够量一两次推送。

## 用到的接口

- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [抓公众号文章一直报 200013 freq control，怎么解决？](https://okdata.online/zh/answers/wechat-200013-freq-control/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/okdataapi/wechat-article-export

更新于 2026-11-28
