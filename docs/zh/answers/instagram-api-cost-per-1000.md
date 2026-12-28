网页版：https://okdata.online/zh/answers/instagram-api-cost-per-1000/

# 通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？

> Instagram 帖子、评论、主页资料每 1000 条多少钱：Meta 官方接口能读什么，okdata 每次调用的价格和实测每页条数，以及按次、按月、按结果计费的服务怎么算。

**简短回答：**在 okdata 上，1000 条 Instagram 公开帖子花 $0.42（每页 12 条、$0.005），1000 个主页资料花 $5.00，1000 条评论约 $0.53，因为 2026 年 12 月 18 日实测两次调用分别返回 8 条和 11 条评论，每次 $0.005。Meta 官方接口没有标价，但评论只能读你的应用用户自己帖子下的，其他专业账号只能通过 Business Discovery 读，话题标签每个账号每 7 天最多查 30 个。

跨境电商和出海品牌找海外达人（KOL）时，通常要三样东西：达人主页（粉丝数）、最近发的帖子、粉丝在评论区说什么。比如先筛 200 个候选达人，每人拉一次主页资料、一页最近帖子，在 okdata 上是 $2.00；再从竞品帖子下拉 1000 条评论看买家反馈，大约多花 $0.53。下面的表说明这些数字怎么来的，以及 Meta 官方接口在同样的事情上能给什么。

## 1000 条 Instagram 帖子、评论和主页资料要多少钱

| 任务 | Instagram 官方接口（Meta） | okdata 每次调用 | 每次返回条数（2026-12-18 实测） | okdata 每 1000 条 |
|---|---|---|---|---|
| 某个账号的帖子 | 你的应用用户自己的帖子；其他专业账号的已发布帖子要走 Business Discovery，每小时限 200 × 应用用户数次 | $0.005 | 12 | $0.42 |
| 话题标签下的帖子 | 标签搜索：每个账号每周最多 30 个不同标签，最新帖子只有最近 24 小时，需要 Instagram Public Content Access 功能 | $0.005 | 10 | $0.50 |
| 帖子下的评论 | 只能读你的应用用户自己帖子下的评论，别人帖子的一条也读不到 | $0.005 | 8 和 11 | 约 $0.53 |
| 主页资料 | Business Discovery：专业账号的基础资料和指标；受年龄限制的账号查不到 | $0.005 | 1 | $5.00 |

“每 1000 条”是单次价格除以每次实际返回条数再乘 1000，不足一页按一页算。评论满页最多 15 条，按满页算 1000 条是 $0.335；我们实测两页只有 8 条和 11 条，所以按约 106 次调用做预算。官方接口没有标价，但要先注册 Meta 应用、自己有专业账号；应用要服务不归你拥有或管理的专业账号时，还要过应用审核和企业验证。官方这一列背后的具体限制见 [Instagram Graph API 有哪些限制](/zh/answers/instagram-graph-api-limits/)。

## 其他几类服务怎么计费

| 服务类型 | 怎么收费 | 1000 条怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次返回一页或一个主页 | 单次价格 ÷ 每页实际条数 × 1000 | 评论页、帖子页实际有多满；主页资料是不是比帖子贵 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定请求次数或积分 | 月费 ÷ 额度全部用完能拿到的条数 | 用不满额度，单条成本就更高；一次 Instagram 请求扣几个积分 |
| 按结果计费的爬虫平台 | 按条或按每 1000 条结果计价，有的另收运行时长费 | 每 1000 条结果的单价，加上另收的运行费用 | 每次运行有没有最低消费；查主页资料算不算一条结果 |

## 实测怎么做的

2026 年 12 月 18 日（北京时间），我们用测试 key 调用了下面几个接口，数了返回条数：

- [账号帖子](/zh/apis/instagram/users/posts/list/) @nasa：12 条，扣费 $0.005；
- [标签帖子](/zh/apis/instagram/hashtags/posts/list/) #desksetup：10 条，扣费 $0.005；
- [帖子评论](/zh/apis/instagram/posts/comments/list/)，NASA 两条分别有 6,686 和 5,155 条评论的帖子：返回 8 条和 11 条，各扣 $0.005，合计 19 条 $0.01，折合每 1000 条约 $0.53；
- [账号资料](/zh/apis/instagram/users/get/) @nasa：一个主页，含粉丝数、关注数、帖子数，扣费 $0.005。

表里的价格取自实时价目表，上面的金额是测试调用当时实际扣的。不同帖子的评论页满不满差别不小，大批量采集前先拿你关心的帖子试一页。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/instagram/list/post_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=DgqSvVqn29N"
```

新注册的账户一般自带 $0.20 试用额度，够调几十次这样的接口。

## 相关

- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](/zh/answers/instagram-graph-api-limits/)
- [不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？](/zh/answers/instagram-comments-api-other-accounts/)
- [怎么用 API 查一个 Instagram 账号的粉丝数？](/zh/answers/instagram-follower-count-api/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](/zh/answers/tiktok-api-cost-per-1000/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](/zh/answers/social-media-comments-cost-per-1000/)

## 用到的接口

- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) `instagram.users.posts.list`：$0.005/次 · 每页约 12 条帖子
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) `instagram.users.get`：$0.005/次

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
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
- [Meta for Developers：Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (读取于 2026-12-18)
- [Meta for Developers：Hashtag Search 指南](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (读取于 2026-12-18)
- [Meta for Developers：评论管理（Comment moderation）](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/comment-moderation/) (读取于 2026-12-18)
- [Meta for Developers：Graph API 限流](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.facebook.com/docs/instagram-platform/overview/

更新于 2026-12-18
