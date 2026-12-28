网页版：https://okdata.online/zh/answers/tiktok-research-api-access/

# TikTok Research API 谁能申请？每天能调多少次？企业能用吗？

> TikTok Research API 只对符合条件的非营利研究者开放，每天 1000 次请求、最多 10 万条记录。为什么企业和国内团队申请不了，公开视频和评论还能怎么拿、多少钱。

**简短回答：**TikTok Research API 只开放给通过审核的非商业研究者，企业、广告主、创作者都申请不了，资格名单里也没有中国的高校和机构；要拿 TikTok 公开视频和评论，可以用 okdata 按次调用，视频搜索每页约 30 条、$0.0025。获批项目每天 1000 次请求、最多 10 万条记录（视频和评论接口每次最多返回 100 条），每天 UTC 0 点重置；申请人要属于美国、欧洲经济区、英国、加拿大或瑞士的高校，欧盟的非营利研究机构，或研究青少年网络安全的巴西高校和非营利组织。

做 TikTok 出海的团队，常有人想走官方：去 TikTok for Developers 申请 Research API，拿竞品视频和评论区数据做分析。先看 FAQ 里这一条：“我是创作者、广告主或商业用户，能申请 Research Tools 吗？”官方回答只有一个词：No。品牌方、代理商、TikTok Shop 商家、MCN 的数据团队都属于这一类。

## 谁能申请

TikTok 产品页列出的资格（2026 年 12 月 18 日查阅）：

- 美国、欧洲经济区、英国、加拿大或瑞士的**高校**；
- 欧盟境内的**非营利或独立研究机构**，官方说目前只对美国、英国、瑞士、挪威、冰岛和列支敦士登的部分研究者做内测；
- 研究青少年网络安全的**巴西高校或非营利组织**。

地区和机构之外，还要求独立于商业利益、以非营利方式做研究、公开经费来源、提交明确的研究计划、承诺数据安全、提供伦理审查证明；博士生还要附导师推荐信。获批的非学术非营利机构在 TikTok 的虚拟计算环境（VCE）里使用数据，安全管控很严。光有开发者账号不够，审核一般 4 周内回复。名单里没有中国大陆的机构，国内高校同样申请不了。

## 官方额度和费用（2026-12-18 查阅官方文档）

| 项目 | 限制 | 说明 |
|---|---|---|
| 请求次数 | 每天 1000 次 | 同一获批机构共用，UTC 0 点重置 |
| 记录条数 | 每天最多 10 万条 | 视频和评论接口每次最多返回 100 条 |
| 粉丝和关注列表 | 每天最多 200 万条 | 每天最多 2 万次调用，每次最多 100 条 |
| VCE 测试阶段 | 每天最多 5000 条 | 仅限获批使用 VCE 的机构 |
| 数据时效 | 新视频最长 48 小时后才能搜到 | 播放量、粉丝数等最长 10 天才更新，视频查询走的是归档数据 |
| 访问令牌 | 每 2 小时过期 | |
| 团队 | 主申请人加最多 9 名合作者 | 其他机构的合作者要单独申请 |
| 提额 | 可发邮件申请 | 官方明说不能破例 |
| 费用 | 未列价格 | [FAQ](https://developers.tiktok.com/doc/research-api-faq/) 和[产品页](https://developers.tiktok.com/products/research-api/)只写资格和额度，没写收费 |

能拿到的数据包括公开视频（互动数、语音转文字、字幕、发布时间、时长）、评论（内容、点赞、回复数、时间）和账号（简介、粉丝数、粉丝和关注列表、点赞/置顶/转发的视频）。

## 另一个官方接口：Display API

[Display API](https://developers.tiktok.com/doc/display-api-overview/) 普通应用也能接，但只能读登录并授权你应用（`user.info.basic`、`video.list` 权限）的用户：他们的资料和他们自己最近的视频。`/v2/user/info/`、`/v2/video/list/`、`/v2/video/query/` 默认各自每分钟 600 次（一分钟滑动窗口）。它不能搜索，也读不了没授权你的账号，详见[这一篇](/zh/answers/tiktok-display-api-other-accounts/)。

## 什么时候官方接口就够用

- 你在名单内的高校或非营利机构，做公共利益研究：直接申请，每天 10 万条、一个月最多 300 万条，大多数课题够用。
- 你只需要登录你产品的达人数据，比如达人主页展示、合作管理工具：用 Display API。
- 你是品牌、代理商、跨境卖家，或者团队在国内：两个官方接口都拿不到别人账号的视频和评论。

## 同样的活在 okdata 上花多少钱

okdata 不用申请，有 API key 就能调，按次计费；新注册的账户一般自带 $0.20 试用额度。

| 任务 | 调用次数 | okdata 费用 |
|---|---|---|
| 按关键词拿 1000 条视频 | 34 | $0.085 |
| 一条视频下 1000 条评论 | 20 | $0.05 |
| 一个账号最近 100 条视频 | 10 | $0.025 |
| 100 个达人主页资料 | 100 | $0.25 |

2026 年 12 月 18 日实测：[视频搜索](/zh/apis/tiktok/videos/search/)搜 “standing desk” 一次返回 30 条；NASA 一条有 12,340 条评论的视频，[评论接口](/zh/apis/tiktok/videos/comments/list/)一次返回 50 条；[账号视频列表](/zh/apis/tiktok/users/videos/list/)每次 10 条。更细的拆分，以及按月、按结果计费的服务怎么算，见[1000 条 TikTok 视频或评论要多少钱](/zh/answers/tiktok-api-cost-per-1000/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=standing desk"
```

## 相关

- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](/zh/answers/tiktok-research-api-alternative/)
- [TikTok Display API 能读取别人账号的视频和评论吗？](/zh/answers/tiktok-display-api-other-accounts/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](/zh/answers/tiktok-api-cost-per-1000/)
- [官方 API 和数据 API 怎么选](/zh/compare/official-apis-vs-data-apis/)

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`：$0.0025/次 · 每页约 10 条视频
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [Node.js 智能体（Vercel AI SDK）怎么把 TikTok、YouTube 数据做成工具？](https://okdata.online/zh/answers/node-agent-tiktok-youtube-tools/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)

## 资料来源

- [TikTok for Developers：Research API（申请资格与流程）](https://developers.tiktok.com/products/research-api/) (读取于 2026-12-18)
- [TikTok for Developers：Research Tools 常见问题（额度、资格）](https://developers.tiktok.com/doc/research-api-faq/) (读取于 2026-12-18)
- [TikTok for Developers：About Research Tools（2026-11-26 更新）](https://developers.tiktok.com/doc/about-research-api/) (读取于 2026-12-18)
- [TikTok for Developers：Display API 概览（2026-11-26 更新）](https://developers.tiktok.com/doc/display-api-overview/) (读取于 2026-12-18)
- [TikTok for Developers：Rate Limits（2026-11-30 更新）](https://developers.tiktok.com/doc/tiktok-api-v2-rate-limit/) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.tiktok.com/doc/research-api-faq/
- https://developers.tiktok.com/products/research-api/

更新于 2026-12-18
