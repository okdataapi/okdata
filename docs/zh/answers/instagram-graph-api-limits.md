网页版：https://okdata.online/zh/answers/instagram-graph-api-limits/

# Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？

> Meta 文档里的 Instagram Graph API 限流、话题标签上限和权限级别，能从别人的账号读到什么、读不到什么，以及按次读取公开帖子和评论的价格。

**简短回答：**Instagram Graph API 只完整服务登录授权你应用的专业账号；对不归你管的账号，只能通过 Business Discovery 读其他专业账号的粉丝数和已发布帖子，或者按话题标签搜帖子，评论一条也读不到，而 okdata 可以按次读取这些账号的公开帖子和评论，帖子每页约 12 条、$0.005。Meta 的限制：多数接口每 24 小时 4800 × 账号曝光次数，Business Discovery 和话题标签搜索每小时 200 × 应用用户数，每个账号滚动 7 天内最多查 30 个不同话题标签，标签下的最新帖子只覆盖最近 24 小时。

出海品牌的海外社媒团队，或者帮品牌做 Instagram 代运营的公司，最常碰到的就是 Graph API 的这条边界：客户自己的账号授权给你的应用之后，帖子、评论、洞察数据、发帖几乎都能用接口做；可客户想要的竞品月报、找海外达人（KOL）要看的评论区，接口就帮不上了。竞品账号最多拿到 Business Discovery 给的粉丝数和帖子，评论区完全读不到。

## Meta 文档里的限制（2026-12-18 查阅）

| 项目 | 限制 | 说明 |
|---|---|---|
| 服务对象 | Instagram 专业账号（商家或创作者） | 你的应用用户必须有专业账号 |
| 标准权限（Standard Access） | 所有应用默认 | 给应用里有角色的人用，比如你自己拥有或管理的账号 |
| 高级权限（Advanced Access） | 要过应用审核（App Review）和企业验证 | 服务不归你拥有或管理的专业账号时必须申请 |
| 多数接口 | 每 24 小时调用数 = 4800 × 曝光次数 | 按“应用 + 应用用户”分别计算；曝光次数指该账号内容过去 24 小时被看到的次数 |
| Business Discovery、话题标签搜索 | 每小时调用数 = 200 × 用户数 | 平台级限流，用户数按应用的日活用户算 |
| 话题标签 | 每个账号滚动 7 天内最多 30 个不同标签 | 取某标签的最新或热门帖子也算一次；需要 Instagram Public Content Access 功能和 `instagram_basic` 权限 |
| 标签最新帖子（recent_media） | 只返回最近 24 小时发布的帖子，每页最多 50 条 | 不含推广帖，也不一定按时间排序 |
| 标签热门帖子（top_media） | 2027 年 2 月 16 日起每次查询最多 200 条 | Meta 已公布的调整 |
| 评论 | 只能读你的应用用户自己发布的内容下的评论 | 应用用户作为合作者的帖子，评论只能读、不能管理 |
| 私信 Conversations API | 每个专业账号每秒 2 次 | 消息类接口 |
| 帖子和 Reels 评论的私信回复 | 每个专业账号每小时 750 次 | 消息类接口 |
| 费用 | 未列价格 | [概览](https://developers.facebook.com/docs/instagram-platform/overview/)和[限流](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/)文档只写限制和审核要求，没写收费 |

## 不归你管的账号，官方接口能读到什么

- **Business Discovery**：用你自己的专业账号，按用户名查另一个专业账号，拿到粉丝数、帖子数这类基础资料和指标，以及它已发布的帖子。受年龄限制的账号查不到，调用计入每小时的平台限流。
- **话题标签搜索**：带某个标签的公开帖子，受每周 30 个标签和最近 24 小时窗口的限制。
- **读不到**：别人帖子下面的评论。评论接口只认你的应用用户自己的帖子，竞品评论区拿不到，详见[这一篇](/zh/answers/instagram-comments-api-other-accounts/)。

## 什么时候官方接口就够用

- 账号归你管：给自己或客户的专业账号回评论、发帖、看洞察数据，这正是 Graph API 的本职，Meta 也没列收费。
- 只要少量竞品数字：几个专业账号的粉丝数和最近帖子，Business Discovery 够用。
- 只跟几个活动标签：每周不超过 30 个，而且至少每天取一次，因为最新帖子只回溯 24 小时。

要读竞品评论区、每周查几十上百个标签，或者不想注册 Meta 应用、走应用审核，官方接口就不够了。

## 同样的活在 okdata 上花多少钱

okdata 用一个 API key 读取 Instagram 公开数据，按次计费，你这边不需要 Meta 应用，也不需要专业账号；新注册的账户一般自带 $0.20 试用额度。

| 任务 | 调用次数 | okdata 费用 |
|---|---|---|
| 公开账号的 1000 条帖子 | 84 | $0.42 |
| 某个标签下 1000 条帖子 | 100 | $0.50 |
| 竞品帖子下 1000 条评论 | 约 106 | 约 $0.53 |
| 100 个账号的主页资料（含粉丝数） | 100 | $0.50 |

评论这一行来自 2026 年 12 月 18 日的实测：NASA 两条帖子各调一次，分别返回 8 条和 11 条评论，每次 $0.005。满页最多 15 条，按满页算 1000 条是 $0.335。对应接口：[账号帖子](/zh/apis/instagram/users/posts/list/)、[帖子评论](/zh/apis/instagram/posts/comments/list/)、[标签帖子](/zh/apis/instagram/hashtags/posts/list/)、[账号资料](/zh/apis/instagram/users/get/)。按每 1000 条拆开的对比见[1000 条 Instagram 帖子、评论或主页资料要多少钱](/zh/answers/instagram-api-cost-per-1000/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/instagram/list/user_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "username=nasa"
```

## 相关

- [不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？](/zh/answers/instagram-comments-api-other-accounts/)
- [怎么用 API 拿到某个 Instagram 话题标签下的帖子？](/zh/answers/instagram-hashtag-posts-api/)
- [怎么用 API 查一个 Instagram 账号的粉丝数？](/zh/answers/instagram-follower-count-api/)
- [官方 API 和数据 API 怎么选](/zh/compare/official-apis-vs-data-apis/)

## 用到的接口

- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) `instagram.users.posts.list`：$0.005/次 · 每页约 12 条帖子
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) `instagram.users.get`：$0.005/次

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？](https://okdata.online/zh/answers/instagram-mcp-server-claude/)
- [怎么找到某个细分领域的 Instagram 博主，并按粉丝数排序？](https://okdata.online/zh/answers/find-instagram-creators-by-niche/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？](https://okdata.online/zh/answers/instagram-comments-api-other-accounts/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)

## 资料来源

- [Meta for Developers：Instagram Platform 概览（权限级别、限流）](https://developers.facebook.com/docs/instagram-platform/overview/) (读取于 2026-12-18)
- [Meta for Developers：Graph API 限流](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/) (读取于 2026-12-18)
- [Meta for Developers：Hashtag Search 指南（7 天 30 个标签、top_media 调整）](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (读取于 2026-12-18)
- [Meta for Developers：IG Hashtag recent_media 参考](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag/recent-media/) (读取于 2026-12-18)
- [Meta for Developers：Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (读取于 2026-12-18)
- [Meta for Developers：评论管理（Comment moderation）](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/comment-moderation/) (读取于 2026-12-18)
- [Meta for Developers：Instagram Platform 应用审核](https://developers.facebook.com/docs/instagram-platform/app-review/) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.facebook.com/docs/instagram-platform/overview/
- https://developers.facebook.com/docs/graph-api/overview/rate-limiting/

更新于 2026-12-18
