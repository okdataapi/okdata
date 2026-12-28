网页版：https://okdata.online/zh/answers/find-wechat-official-account-id/

# 怎么查一个公众号的 biz 和原始 ID（gh_ 开头）？

> 从公众号名称查到原始 ID（gh_…）、微信号和 __biz：用接口批量查，或者手动从文章网页源码里找，以及不同工具各要哪个 ID。

**简短回答：**用 okdata 的公众号搜索按名称搜，每个结果都带原始 ID（gh_…）和微信号，加 view=full 还能拿到 __biz。按返回的账号数计费，每个 $0.064，单次最多 $0.64。只查一两个号的话，打开任意一篇文章看网页源码也能免费找到这两个 ID。

投放方案里列了 60 个公众号名称，可要导进去的工具都只认 ID。[公众号搜索](/zh/apis/wechat_mp/accounts/search/)就是把名称换成 ID 的那一步：传入名称，返回匹配的公众号，每个都带原始 ID（gh_ 开头）、有设置的话还有微信号，外加名称、头像和一个含 `__biz` 的主页链接。

## 几个 ID 分别是什么

| ID | 长什么样 | 在结果的哪里 | 谁要用它 |
|---|---|---|---|
| 原始 ID | `gh_363b924965e9` | 搜索结果的 `id` | okdata 的[历史文章接口](/zh/apis/wechat_mp/accounts/articles/list/)，很多监测工具 |
| 微信号 | 一串短的英文数字，比如 `brand_news` | `username` | 历史文章接口也认；平时互相推荐用的就是它 |
| biz | `MzA5NTI3MjIwMA==` | 主页 `url` 里，`view=full` 时也在 `ext.biz` | 主页链接、老一些的爬虫、部分数据导出 |

原始 ID 跟着账号一辈子不变，名称却能改，长得像的号也不少，所以表格里存 gh_ ID，别存名称。

## 批量查

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=36氪" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=id,name,username,url,ext.biz,ext.last_published_at"
```

存 ID 之前先核对每个结果的 `name`。用常见词搜会出来好几个号，要找的那个不一定排第一；`ext.last_published_at` 能帮你排除早就停更的同名号。

## 费用

公众号接口里只有搜索是按结果计费的：每返回一个号 $0.064，单次最多 $0.64。用完整名称搜，通常只返回一个或几个号，花不了多少；用宽泛的关键词，可能返回满满一页 10 个。

| 批量 | 搜索次数 | 最多花费 |
|---|---|---|
| 1 个号 | 1 | $0.64 |
| 投放方案里的 60 个号 | 60 | $38.40 |

最多花费是按每次都返回满一页估的，用准确名称搜，实际会低很多。

## 手动查

只查一个号的话，在电脑浏览器里打开它的任意一篇文章，查看网页源代码，搜 `__biz` 和 `gh_`，两个 ID 都在里面。微信里打开公众号主页，也能看到微信号。不花钱，三五个号完全够用，超过十个就开始累了。

## 还要知道的

- 搜索找的是公众号，不是文章。从 ID 拿文章列表要用[历史文章接口](/zh/apis/wechat_mp/accounts/articles/list/)，它认 gh_ ID 或微信号，不认 biz。
- 做过账号迁移的公众号，原始 ID 会换成新号的，要重新搜一次。
- 搜索执行时会先从余额里冻结单次最高费用（$0.64），结束后没用掉的部分马上退回。余额不够时，第一页会按余额能覆盖的账号数缩短返回，而不是直接失败；带 `cursor` 的后续翻页仍需余额够冻结完整金额。
- 搜索结果里的粉丝数是第三方数据库的估算值，`ext.followers_note` 里写明了这一点。监测竞品时怎么用这些数据，见[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [为什么 ChatGPT、Claude 打不开公众号文章链接？怎么让 AI 读到全文？](https://okdata.online/zh/answers/ai-read-wechat-article-link/)
- [公众号怎么用 RSS 订阅？](https://okdata.online/zh/answers/wechat-official-account-rss-feed/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/wnma3mz/wechat_articles_spider/issues/5

更新于 2026-11-12
