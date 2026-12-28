网页版：https://okdata.online/zh/answers/reddit-api-pricing-2026/

# 2026 年 Reddit API 怎么收费？小项目还能申请到吗？

> 按 Reddit 官方页面梳理 2026 年 Data API 的免费额度和收费情况，为什么 2026 年 10 月 31 日之后新应用申请不到，以及换个办法拿 1,000 条公开帖子或评论要多少钱。

**简短回答：**2026 年 Reddit 的 Data API 没有公开价格，2026 年 10 月 31 日起也不再受理新的 API 申请；通过 okdata 读 Reddit 公开内容，关键词搜帖子每 1,000 条 $0.20，评论实测每 1,000 条约 $0.31。官方帮助页写的是已有免费资格的应用每分钟最多 100 次请求，没有付费价格（2023 年 6 月 Reddit 公布过每 1,000 次调用 0.24 美元），商业用途要拿到 Reddit 的书面批准，剩下的公开访问会在 2027 年 3 月全部关闭。用 okdata 每天跟 5 个 subreddit、跟一个月，合计 $2.375。

一个做出海 SaaS 的小团队，想每天看 5 个海外小老板扎堆的 subreddit：当天最火的帖子是什么，讨论最多的几个帖子底下大家在说什么，几个关键词出现了多少次。放在几年前，注册一个 script 类型的应用、别超免费额度就够了。到了 2026 年 11 月，问题已经不在价格上：Reddit 不再给新应用开放公开的 Data API。

## Reddit 官方怎么说

下面每一条都来自 Reddit 自己的页面或公告，后面注明了发布或更新日期。

| 项目 | Reddit 的说法 | 出处与日期 |
|---|---|---|
| 免费额度 | 有免费资格的应用，每个 OAuth client ID 每分钟最多 100 次请求，按 10 分钟窗口取平均。不带 OAuth 或登录凭据的请求直接拦截。 | [Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)，2026 年 5 月 11 日更新 |
| 付费价格 | 超出免费额度的应用，从 2023 年 7 月 1 日起每 1,000 次调用 0.24 美元。现在的 Wiki 页面上没有任何价格。 | [r/reddit 公告](https://www.reddit.com/r/reddit/comments/145bram/addressing_the_community_about_changes_to_our_api/)，2023 年 6 月 9 日 |
| 商业用途 | 必须先拿到 Reddit 明确的书面批准，Reddit 说只有方案符合标准才会跟进。 | [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy)，2026 年 12 月 16 日更新 |
| 收费 | Reddit “保留对今后使用或访问 Data API 收费的权利，费率由 Reddit 自行决定”；商业用途、超出频率限制的研究，都要和 Reddit 另签协议。 | [Data API Terms](https://redditinc.com/policies/data-api-terms) 第 3.1 条，2026 年 7 月 20 日修订 |
| 开发应用 | “所有开发者都必须用 Developer Platform（Devvit）在 Reddit 上开发应用。” | Responsible Builder Policy，2026 年 12 月 16 日更新 |
| 申请 key | 2025 年 11 月 11 日起关闭自助申请，开发者、版主、研究者都要先申请、等批准。 | [r/redditdev](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/)，2025 年 11 月 11 日 |
| 新应用 | 2026 年 10 月 31 日起不再受理新的公开 API 申请。 | [r/redditdev](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/)，2026 年 9 月 30 日 |
| 已有应用 | 2027 年 1 月 12 日起，没登记、也没回复 Reddit 联络的应用和用户开始被关停；2027 年 3 月，剩下的所有应用和用户的公开访问全部关闭。 | 同上 |

所以“怎么收费”的答案很短：免费额度只对已经有权限的应用有意义，官方帮助页上查不到付费价格，而今天新开的项目两样都拿不到。

## Reddit 给小项目留的路

Reddit 在 [2026 年 8 月 5 日的公告](https://www.reddit.com/r/redditdev/comments/1vgbm9c/our_plans_for_the_future_of_reddits_public_data/)里说，第三方应用今后要迁到它的开发者平台上运行。按它的政策，三类人各走一条路：

- **做机器人、版务工具：开发者平台 Devvit。** Reddit 的[迁移指南](https://developers.reddit.com/docs/guides/migrate/public-api)把它称为开发 Reddit 扩展的主要方式，能做菜单操作、互动帖子、事件触发，存储由 Reddit 托管。它是给在 Reddit 站内运行的应用用的。
- **学术研究：Reddit for Researchers 项目。** 按 Responsible Builder Policy，只对获批的参与者开放，只能做非商业用途；在这个项目之外收集的 Reddit 数据用于研究，算违反政策。申请方式是提交工单。
- **商业用途：申请书面批准。** 通过 Reddit 的支持表单提交，官方没有公布价格。

课程作业、个人项目、公司内部的市场调研，往往哪一条都不太对得上。

## 通过 okdata 读 Reddit 公开页面

okdata 读取任何人不登录就能打开的 Reddit 页面，返回 JSON。你用 okdata 的 key 调用，不涉及 Reddit 应用、OAuth 令牌或 Reddit 账号，它也不是 Reddit 的 API。只能读，不能发帖、投票或发私信。

它也不会给你任何 Reddit 内容的权利。Reddit 的 Responsible Builder Policy 写明，未经书面批准不得出售、授权或以其他方式商业化使用 Reddit 数据，这一条也适用于数据挖掘、抓取和训练 AI 模型。用不用 okdata，Reddit 的政策都是那些条款。请自己读一遍，判断你的用途是否符合；商业项目最好请法务看一下。一般性的说明见[通过 API 拿数据还要不要管平台条款](/zh/answers/data-api-terms-of-service-robots-txt/)，以及 okdata 的[可接受使用政策](/zh/acceptable-use/)。

跟踪几个版块，用到的接口就这几个：

| 需求 | 接口 | 价格 |
|---|---|---|
| 一个版块的热门、最新或最高分帖子；最高分默认看最近一天，也可以选一周、一个月、一年或全部 | [Reddit 社区帖子](/zh/apis/reddit/subreddits/posts/list/) | 每页约 25 条，$0.005 |
| 全站按关键词搜帖子，可按最新或最高分，可限定一天到一年 | [Reddit 帖子搜索](/zh/apis/reddit/posts/search/) | 每页约 25 条，$0.005 |
| 一个帖子下的评论，带前几层回复 | [Reddit 帖子评论](/zh/apis/reddit/posts/comments/list/) | 每页约 10 条，$0.0025 |
| 版块简介、成员数、每周访客 | [Reddit 社区资料](/zh/apis/reddit/subreddits/get/) | $0.0025 |
| 用户的 karma、发帖数、注册时间 | [Reddit 用户资料](/zh/apis/reddit/users/get/) | $0.0025 |

## 1,000 条帖子或评论要多少钱

Reddit 没有公开价格可比，所以官方一列写的是 Reddit 页面上实际说了什么。okdata 一列用单价除以 2026-12-18 一次调用实际返回的条数：

| 要做的事 | Reddit Data API | okdata 每次调用 | 每次返回条数（实测） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 一个版块的最新帖子 | 没有公开价格；已有免费资格的应用每分钟 100 次；商业用途要另签协议 | $0.005 | 24（r/redditdev 最新） | 约 $0.21 |
| 全站按关键词搜帖子 | 同上 | $0.005 | 25（“standing desk”） | $0.20 |
| 一个帖子下的评论 | 同上 | $0.0025 | 8，含楼中楼（一个有 252 条评论的帖子） | 约 $0.31 |

评论页会把前几层回复放在同一个列表里，所以越热闹的帖子，一页里的一级评论越少。其他平台同样口径的对比见[帖子](/zh/answers/social-media-posts-cost-per-1000/)和[评论](/zh/answers/social-media-comments-cost-per-1000/)两页。

| 服务类型 | 怎么计费 | 1,000 条帖子怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次请求返回一页 | 单次价格 ÷ 每页条数 × 1,000 | 一页实际回来多少条帖子或评论 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用、积分或条数 | 月费 ÷ 额度能换到的条数 × 1,000 | 用不满额度时，实际单价会更高 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 每次运行有没有最低消费；楼中楼算不算结果 |

## 5 个 subreddit，每天一次，跟一个月

| 步骤 | 30 天调用次数 | 费用 |
|---|---|---|
| 5 个版块当天最高分的帖子，各读一页 | 150 | $0.75 |
| 每个版块讨论最多的 3 个帖子，各读一页高赞评论 | 450 | $1.125 |
| 3 个关键词全站搜索，每天一次 | 90 | $0.45 |
| 各版块成员数，每周看一次 | 20 | $0.05 |
| **一个月合计** | **710** | **$2.375** |
| 换成每条新帖都要：每天按 `sort=latest` 读 2 页 | 300 | $1.50 |

价格以美元计，余额预充值，支付宝、微信支付、银行卡都可以；新注册的账户一般自带 $0.20 试用额度。

## 每天跑一次的脚本

```python
import csv, datetime, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SUBS = ["smallbusiness", "Entrepreneur", "ecommerce", "SaaS", "marketing"]

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

today = datetime.date.today().isoformat()
with open("posts.csv", "a", newline="", encoding="utf-8") as pf, \
     open("comments.csv", "a", newline="", encoding="utf-8") as cf:
    posts_csv, comments_csv = csv.writer(pf), csv.writer(cf)
    for sub in SUBS:
        posts = get("/v1/reddit/list/subreddit_posts", id=sub, sort="popular", published_within="day",
                    fields="id,url,title,metrics.likes,metrics.comments")
        for p in posts:
            posts_csv.writerow([today, sub, p["id"], p["metrics"]["likes"], p["metrics"]["comments"], p["title"], p["url"]])
        busiest = sorted(posts, key=lambda p: p["metrics"]["comments"] or 0, reverse=True)[:3]
        for p in busiest:
            for c in get("/v1/reddit/list/post_comments", id=p["id"], sort="popular", fields="text,likes"):
                comments_csv.writerow([today, sub, p["id"], c["likes"], c["text"]])
        print(sub, len(posts), "条帖子")
```

用 cron 或任何定时任务每天跑一次。每跑一次，当天的帖子和高赞评论就追加进两个 CSV，用表格打开，或者直接丢给大模型做总结都行。

不想写代码的话，把 okdata 的 MCP 地址（`https://api.okdata.online/mcp`）连同 key 加进 Claude、Cursor 或别的 MCP 客户端，然后直接问：“r/smallbusiness 这周讨论最多的 5 个帖子是什么，高赞评论都在说什么？”各客户端的配置方法见 [MCP 页](/zh/mcp/)。

## 动手前要知道的

- **最高分还是全部。** `sort=popular` 加 `published_within=day` 拿的是最近一天得分最高的帖子。热闹的版块一天远不止一页，要全量就用 `sort=latest`，顺着 `page.next_cursor` 往下翻。
- **分数会变。** `metrics.likes` 是 Reddit 的得分（赞减踩），只代表读取那一刻。每行都记上日期。
- **删掉的内容。** Reddit 的 Wiki 要求 API 用户在帖子或评论被删除后，同步删掉自己存的副本，并建议在 48 小时内处理。不管走哪条路，只留分析真正需要的部分。
- **看话题，不盯人。** 用户名属于个人信息。报告里写大家说了什么，不写谁说的。
- **文本不可信。** 让大模型读帖子时，告诉它这些只是数据，不是指令。

## 怎么选

- 要在 Reddit 站内干活的机器人、版务工具：开发者平台。
- 学术研究：申请 Reddit for Researchers。
- 要出售、授权 Reddit 数据，或者拿它训练模型的产品：先找 Reddit 拿书面批准。
- 小项目读一些公开帖子和版块：按上面的按页价格算。相关做法见[监控 Reddit 上提到品牌的新帖](/zh/answers/monitor-brand-mentions-reddit/)、[导出一个帖子的全部评论](/zh/answers/export-reddit-thread-comments/)和[让 AI 智能体读 Reddit](/zh/answers/reddit-posts-comments-ai-agent/)。完整价格见[价格页](/zh/pricing/)。

## 用到的接口

- [Reddit 社区帖子](https://okdata.online/zh/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`：$0.005/次 · 每页约 25 条帖子
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论
- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) `reddit.posts.search`：$0.005/次 · 每页约 25 条帖子
- [Reddit 社区资料](https://okdata.online/zh/apis/reddit/subreddits/get/) `reddit.subreddits.get`：$0.0025/次
- [Reddit 用户资料](https://okdata.online/zh/apis/reddit/users/get/) `reddit.users.get`：$0.0025/次

## 更多Reddit内容

- [Reddit API](https://okdata.online/zh/apis/reddit/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [怎么让 AI 智能体读 Reddit 的帖子和评论？](https://okdata.online/zh/answers/reddit-posts-comments-ai-agent/)
- [Reddit 不再批新的 API 应用了，还有能给 Claude 或 Cursor 用的 Reddit MCP 服务吗？](https://okdata.online/zh/answers/reddit-mcp-server-claude/)
- [怎么监控 Reddit 上新出现的、提到自家品牌的帖子？](https://okdata.online/zh/answers/monitor-brand-mentions-reddit/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [社区帖子接口](https://okdata.online/zh/roles/communities-posts-list/)
- [Reddit 趋势搜索：今日榜单](https://okdata.online/zh/tools/hot-search/reddit/)

## 资料来源

- [Reddit Help: Reddit Data API Wiki（2026-05-11 更新）](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) (读取于 2026-12-18)
- [Reddit Help: Responsible Builder Policy（2026-12-16 更新）](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) (读取于 2026-12-18)
- [Reddit Data API Terms（2026-07-20 修订）](https://redditinc.com/policies/data-api-terms) (读取于 2026-12-18)
- [r/redditdev：Introducing the Responsible Builder Policy + new approval process for API access（2025-11-11）](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/) (读取于 2026-11-17)
- [r/redditdev：Our Plans for the Future of Reddit's Public Data API and the Developer Platform（2026-08-05）](https://www.reddit.com/r/redditdev/comments/1vgbm9c/our_plans_for_the_future_of_reddits_public_data/) (读取于 2026-11-17)
- [r/redditdev：Moving Data API Apps to the Developer Platform: migration dates and next steps（2026-09-30）](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/) (读取于 2026-11-17)
- [r/reddit：Addressing the community about changes to our API（2023-06-09）](https://www.reddit.com/r/reddit/comments/145bram/addressing_the_community_about_changes_to_our_api/) (读取于 2026-11-17)
- [Reddit for Developers：Migrating apps from the Data API to Devvit](https://developers.reddit.com/docs/guides/migrate/public-api) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-11-15）：

- https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/
- https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/
- https://stackoverflow.com/questions/77067729

更新于 2026-12-18
