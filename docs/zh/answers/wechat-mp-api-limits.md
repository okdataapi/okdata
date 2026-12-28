网页版：https://okdata.online/zh/answers/wechat-mp-api-limits/

# 微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？

> 新注册公众号每天能调多少次接口（access_token 2000 次、获取发布列表 100 次、每次 20 条），哪些账号能调，为什么官方接口读不到别的公众号文章。按官方文档整理。

**简短回答：**公众号接口按账号每天限额，新注册账号获取 access_token 每天 2000 次、“获取成功发布列表”每天 100 次（每次最多 20 条），而这个列表只返回调用方自己账号（或授权给你第三方平台的账号）已发布的内容，没有读取别的公众号文章的官方接口；要读别人的公众号，okdata 按次收费，文章列表每页 $0.028（10 篇），单篇正文 $0.022。超限会返回 45009，认证账号每月可清零 10 次；2025 年 7 月起，个人主体和未认证的账号被回收了发布列表接口的调用权限。

做公众号矩阵或行业内容分析的团队，常会先想到官方接口：自己的号用接口拉发布记录、看阅读数据，竞品号是不是也能这样拉？答案分两半。自己的号可以，但有每日额度，而且从 2025 年 7 月起个人主体和未认证账号调不了发布列表；别人的号，官方没有接口。下面是官方文档里的具体数字，读取日期 2026-12-18。

## 公众号官方接口的额度和费用（官方文档，2026-12-18 读取）

新注册账号部分接口的每日限额（[接口调用额度说明](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html)）：

| 接口 | 每日限额 | 说明 |
|---|---|---|
| 获取 access_token | 2000 | token 有效期 7200 秒，需要妥善保存；测试号为 200 |
| 发布能力 - 获取成功发布列表 | 100 | 每次 count 取 1 到 20；见下文适用范围 |
| 发布能力 - 通过 article_id 获取已发布文章 | 100 | |
| 发布能力 - 发布接口 | 100 | |
| 草稿箱 - 获取草稿 | 500 | |
| 获取关注者列表 | 500 | 测试号为 100 |
| 获取用户基本信息 | 5,000,000 | 测试号为 500,000 |
| 高级群发接口 | 100 | |
| 发送客服消息 | 500,000 | 测试号为 50,000 |

额度相关的其他规定：

- 超过上限返回 `{"errcode":45009,"errmsg":"api freq out of limit"}`。
- 认证账号可以把实时调用量清零，每个账号每月共 10 次机会（含后台清零和接口清零）。
- 第三方帮公众号调用时，消耗的是公众号自己的 quota。
- 粉丝数超过 10 万、100 万、1000 万时，部分接口的日调用上限会提升，以后台开发者中心标明的数字为准。
- 可以用 [getApiQuota](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html) 查某个接口当天的 daily_limit、used 和 remain。
- 费用：以上接口文档都没有列出调用价格。

谁能调，比额度更关键：

- [获取已发布的消息列表](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html)（freepublish_batchget）：公众号“仅认证”，即只有企业主体已认证的账号能调，服务号可调；文档注明，2025 年 7 月起个人主体账号、企业主体未认证账号及不支持认证的账号将被回收调用权限；没有权限时返回 48001 api unauthorized。它返回的是调用方自己的发布列表，第三方平台拿到授权后可以代授权账号调用。
- [获取发表内容每日阅读数据](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html)（getarticleread）：公众号和服务号都是“仅认证”；数据从 2025-11-01 开始存储，日期范围只能查 1 天。

## 什么时候官方接口就够用

- 管理自己的号：发布、草稿、查自己文章的阅读数据。每天 100 次、每次 20 条，就是每天最多 2,000 条发布记录，对单个账号绰绰有余。
- 你是第三方平台，客户把公众号授权给你，你代他们拉各自的数据。
- 账号是企业主体并且已经认证。个人号和未认证账号，发布列表和阅读数据这两个接口都调不了。

不够用的情况只有一种，但很常见：想看竞品号、行业号、媒体号的文章列表、正文和阅读数。这些账号没有授权给你，官方接口读不到。

## 同样的活在 okdata 上花多少

okdata 读的是任意公众号的公开文章，按次收费，不需要认证账号，新注册的账户一般自带 $0.20 试用额度：

| 要做的事 | 接口 | 花费 |
|---|---|---|
| 一个公众号最近一页文章（标题、链接、发布时间） | [公众号文章列表](/zh/apis/wechat_mp/accounts/articles/list/) | $0.028，每页 10 篇 |
| 一篇文章的正文 | [文章正文](/zh/apis/wechat_mp/articles/get/) | $0.022 |
| 一篇文章的阅读、点赞等数据 | [文章数据](/zh/apis/wechat_mp/articles/metrics/) | $0.045 |
| 盯 20 个公众号，每天各取一页列表，30 天 | 文章列表 ×600 | $16.80 |
| 1,000 篇文章的列表加正文 | 列表 ×100 + 正文 ×1,000 | $24.80 |

2026-12-18 实测：一个公众号的文章列表第一页返回 10 篇，有标题、链接和发布时间，正文要另调文章正文接口。按 1,000 篇算的完整价格见[公众号文章数据 API 多少钱？](/zh/answers/wechat-official-account-api-price/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=gh_363b924965e9
```

`id` 填公众号的原始 ID（gh_ 开头）。不知道原始 ID，可以先用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)找到账号，或看[怎么找公众号的原始 ID](/zh/answers/find-wechat-official-account-id/)。

## 相关

- [公众号文章数据 API 多少钱？](/zh/answers/wechat-official-account-api-price/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](/zh/answers/wechat-article-read-count-api/)
- [怎么不登录导出一个公众号的全部历史文章？](/zh/answers/export-wechat-official-account-articles/)
- [抓公众号文章一直报 200013 freq control，怎么解决？](/zh/answers/wechat-200013-freq-control/)
- [公众号数据 API 对比](/zh/compare/wechat-official-account-data-apis/)

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [公众号次条、第三条以后的文章，阅读比头条少多少？（2026 实测）](https://okdata.online/zh/answers/wechat-headline-vs-secondary-article-reads/)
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

- [微信开放文档：接口调用额度说明](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html) (读取于 2026-12-18)
- [微信开放文档：获取已发布的消息列表（freepublish_batchget）](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (读取于 2026-12-18)
- [微信开放文档：获取发表内容每日阅读数据（getarticleread）](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) (读取于 2026-12-18)
- [微信开放文档：查询 API 调用额度（getApiQuota）](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html) (读取于 2026-12-18)
- [微信开放文档：获取接口调用凭据（access_token）](https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.html) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html
- https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html

更新于 2026-12-18
