网页版：https://okdata.online/zh/answers/douyin-a-bogus-signature/

# 抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？

> 抖音 a_bogus（以及 X-Bogus）签名是什么，大家常用的三种生成办法，为什么都会失效，以及什么情况下可以完全跳过签名照样拿到公开数据。

**简短回答：**a_bogus 是抖音网页端给接口请求加的签名，由混淆过的 JS 根据请求内容和浏览器信息算出来；签名无效，请求就会失败或返回空。只有自己直接调用抖音网页接口时才需要它：通过 okdata 用 API key 就能拿到同样的公开数据，搜索每页 $0.022，评论每页 $0.0025。

在 douyin.com 打开过开发者工具的网络面板，你一定见过它：发往抖音网页接口的每个请求都带一个 `a_bogus=` 参数，一长串字符，每次都不一样。把请求复制出来，去掉它或者用一个过期的，返回的就是空 body 或者 request params 错误。所以“a_bogus 是怎么生成的”才会成为各个抖音爬虫项目里最常见的问题之一。

## 它是什么

`a_bogus` 是请求签名。页面加载的抖音安全脚本是一段高度混淆的 JS，它根据查询参数和请求体、浏览器的 UA 和环境信息以及时间算出这个值。它的前身是 `X-Bogus`。它和其他几样东西一起出现：`msToken`、`ttwid` Cookie，以及 `verifyFp`/`s_v_web_id`。服务端会把它们放在一起校验，所以签名对了、Cookie 不对，照样失败。

## 大家怎么生成它

1. **直接跑抖音自己的脚本。**把 JS 抠出来放进 Node 执行，Python 里常用 execjs 调用。在能用的时候最准，但脚本一更新，或者缺了某个浏览器对象，就会报错。
2. **移植算法。**读懂反混淆后的代码，用 Python 或 Go 重写。运行起来快，但算法一变就得重新逆向。
3. **让真浏览器来签。**用 Playwright 驱动 Chromium，让页面自己发请求。最稳，也最慢最重，而且验证码也会跟着出现。

三种办法有一个共同点：节奏不由你控制。抖音一发新版本，签名器就会失效，直到有人修好为止。

## 什么时候可以跳过

只有你的代码直接和抖音网页接口打交道时，才需要 a_bogus。如果要的是公开数据，比如搜索结果、视频详情、评论、账号作品，交给一个在自己那边维护签名的 API，问题就没了。用 okdata 时，这些都是普通的 HTTPS 调用：

| 需求 | 接口 | 价格 |
|---|---|---|
| 关键词搜索 | [视频搜索](/zh/apis/douyin/videos/search/) | 每页约 7 条，$0.022 |
| 单条视频 | [视频详情](/zh/apis/douyin/videos/get/) | $0.0025 |
| 评论 | [视频评论](/zh/apis/douyin/videos/comments/list/) | 每页 $0.0025 |
| 账号作品 | [账号作品列表](/zh/apis/douyin/users/videos/list/) | 每页 $0.0025 |

## 同样的请求，不用签名

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' \
  --data-urlencode 'sort=latest'
```

如果平台改动真的影响到某个接口，你会收到 `fetch_failed`，并标明可以重试，而不是悄无声息的空列表；请求到了平台的话，这次照常计一次费。详见[错误码说明](/zh/docs/errors/)。

## 什么时候确实需要它

以用户身份做的事，比如点赞、评论、看自己的收藏或私密数据，都需要你自己签名的登录态；目录里没有开放的参数也一样。TikTokDownloader、Douyin_TikTok_Download_API 和 MediaCrawler 这些开源项目对算法变化跟得很紧，想了解最新进展可以去看它们。基于公开数据的调研流程，见[内容调研方案](/zh/solutions/content-research/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [抖音爬虫的签名又失效了，是继续修还是换数据接口？](https://okdata.online/zh/answers/douyin-scraper-broke-signature/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/NEWJO123/dsh-douyin-scroll/issues/2

更新于 2026-11-12
