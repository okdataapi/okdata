网页版：https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/

# 抓取社交媒体上的公开数据合法吗？

> 一般信息，不构成法律意见：美国判例、平台用户协议，以及 GDPR、中国《个人信息保护法》对采集 X、TikTok、YouTube 等平台公开数据意味着什么。

**简短回答：**很多情况下可以，但取决于你在哪里、怎么采、拿数据做什么，下面只是一般信息，具体项目请咨询律师。美国法院认为抓取公开页面一般不算黑客行为，但合同、版权和个人信息方面的法律照样适用。okdata 这样的数据接口只提供公开数据（X 搜索每页 $0.006），但不会替你承担使用数据的法律责任。

本页只是一般信息，不是法律意见。各国法律不同，也在变化，你的项目具体怎么判断，要看只有你和律师才掌握的事实。下面把这个问题通常怎么拆开讲清楚，方便你去问律师时问得更准。

## 决定大多数情况的四个问题

1. **数据是不是公开的？** 不登录就能看到的内容，和登录后、付费墙后、私密账号里的内容，处境完全不同。
2. **怎么采的？** 绕过技术限制、用假账号、给网站造成很大压力，不管采的是什么，风险都会上升。
3. **有没有个人信息？** 用户名、人脸以及任何能识别到具体个人的信息，公开发出来也依然是个人信息。
4. **拿去做什么？** 做汇总分析，和整篇转载、出售个人画像、针对具体个人，在法律上的待遇差别很大。

## 法院和法律怎么说过

- 美国第九巡回法院在 [hiQ 诉 LinkedIn 案](https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn)（2022 年）中认为，抓取公开可访问的个人主页，一般不构成联邦反黑客法意义上的未经授权访问。但在法院就 LinkedIn 的合同主张作出裁决之后，这场纠纷以 hiQ 同意停止抓取并删除数据告终。
- 2024 年 1 月，在 Meta 起诉一家网络数据公司的案子里，美国联邦法院认定 Meta 的用户条款不覆盖对方在未登录状态下抓取 Facebook、Instagram 公开数据的行为。评论普遍强调，这个判决高度依赖个案事实。
- 在国内，新浪微博诉脉脉案（[北京知识产权法院终审认定脉脉构成不正当竞争](https://www.tmtpost.com/2557736.html)）常被引用：法院认为，平台可以对经用户同意、基于自身经营收集的用户数据主张权益。
- 个人信息法律并不豁免公开内容。《个人信息保护法》允许[在合理的范围内处理个人自行公开的信息](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)，对个人权益有重大影响的，仍需取得同意。欧盟 GDPR 同样要求处理个人数据有合法依据，公开与否不影响这一点。
- 帖子正文、图片和视频的著作权属于作者。

## 少采一点，并且写清楚

数据最小化是成本最低的降风险办法。分析大家说了什么，通常不需要知道是谁说的：

```bash
curl -G "https://api.okdata.online/v1/youtube/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=dQw4w9WgXcQ' \
  --data-urlencode 'fields=text,likes,published_at'
```

这样只返回评论内容、点赞和时间，不带作者。

## 数据接口处在什么位置

okdata 提供的是公开数据，你不用登录，也不用交出 Cookie 或账号，比如 [X 帖子搜索](/zh/apis/x/posts/search/)、[TikTok 视频搜索](/zh/apis/tiktok/videos/search/)、[YouTube 视频评论](/zh/apis/youtube/videos/comments/list/)。这解决了你这一侧怎么采的问题，但后两个问题仍然要你自己决定，并和法务确认：保留哪些个人信息、拿数据做什么。以分析为先、尽量不留个人信息的做法，可以参考[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [有没有一个 API 能同时监测品牌在 TikTok、YouTube 和 X 上的讨论？](https://okdata.online/zh/answers/social-listening-api-tiktok-youtube-x/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？](https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/)
- [平台改版或者接口出故障，社媒数据接口会怎样？](https://okdata.online/zh/answers/social-data-api-reliability-failover/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [中华人民共和国个人信息保护法](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) (读取于 2026-11-12)
- [hiQ Labs v. LinkedIn（维基百科）](https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.v2ex.com/t/268607

更新于 2026-11-12
