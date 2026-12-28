网页版：https://okdata.online/zh/answers/reddit-mcp-server-claude/

# Reddit 不再批新的 API 应用了，还有能给 Claude 或 Cursor 用的 Reddit MCP 服务吗？

> 为什么网上的 Reddit MCP 服务都要你填拿不到的 key，以及怎么用一个地址让 Claude 或 Cursor 搜 Reddit、读帖子和评论、跟踪版块。附一次任务的费用。

**简短回答：**有，但不是大多数 README 里那种。GitHub 上的 Reddit MCP 服务一般要用你自己注册的 Reddit 应用的 client ID 和 secret 去调 Reddit 的 Data API，而 Reddit 从 2026 年 10 月 31 日起不再受理新的 API 申请。okdata 的 MCP 服务（https://api.okdata.online/mcp）不需要 Reddit 应用：在 Claude 里加成自定义连接器，或者写进 Cursor 的 mcp.json，智能体就能搜 Reddit（每页约 25 条，$0.005）、读帖子下的评论（每页 $0.0025），也能看任意版块的热门、最新和最高分帖子。把这周 5 个 subreddit 里提到你产品的帖子都找出来，再读讨论最多的 10 个帖子下的评论，约 $0.095。

一家做出海记账软件的创业公司，创始人想每周一让 Claude 回答一个问题：上周 Reddit 上的小老板们怎么评价我们和竞品？她在 GitHub 上找了个 Reddit MCP 服务，装进 Claude Desktop，README 让她填 `REDDIT_CLIENT_ID` 和 `REDDIT_CLIENT_SECRET`。可 Reddit 已经不给新应用发这两样东西了。今天才开始做的人，用不了要自建 Reddit 应用的服务。读 Reddit 公开页面的远程服务能用，而且配一次就行。

## 为什么你找到的服务要你填拿不到的 key

GitHub 上的 Reddit MCP 服务，一般跑在你自己的电脑上，拿你注册的 Reddit 应用的 client ID 和 secret 去调 Reddit 的 Data API。这条路，Reddit 是一步一步关上的：

- **2025 年 11 月 11 日**：关闭自助申请。开发者、版主、研究者都得先申请，等批准（[r/redditdev](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/)）。
- **2026 年 10 月 31 日**：不再受理新的公开 API 申请（[r/redditdev](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/)，2026 年 9 月 30 日发布）。
- **2027 年 1 月 12 日**：没登记、也没回复 Reddit 联络的应用和用户开始被关停。**2027 年 3 月**：剩下所有应用和用户的公开访问全部关闭（同一篇公告）。

不填凭据也不行。Reddit 的 [Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) 写明，不带 OAuth 或登录凭据的请求会被拦下。手里已经有获批应用的，在上面这些日期之前，凭据在这类服务里照常能用。完整时间线、Reddit 官方怎么说 API 收费、给机器人和研究者留的路，见 [2026 年 Reddit API 怎么收费](/zh/answers/reddit-api-pricing-2026/)。

## 不用 Reddit 应用的远程服务

okdata 的 MCP 服务跑在我们这边，你不用装任何东西。它返回的是任何人不登录就能看到的 Reddit 帖子和评论，格式是 JSON。你登录 okdata 或者用 okdata 的 key 就能连，你不用建 Reddit 应用、拿 OAuth 令牌，也不用 Reddit 账号，它也不是 Reddit 的 API。它只能读，不能发帖、评论、投票或发私信。同一个地址还能读 TikTok、YouTube、Instagram 和 X，X 那部分见[给 Claude 用的 X MCP 服务](/zh/answers/x-twitter-mcp-server-claude/)。

它也不会给你任何 Reddit 内容的权利。Reddit 的 [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) 写明，未经 Reddit 书面批准，不得出售、授权或以其他方式商业化使用 Reddit 数据，这一条也适用于数据挖掘、抓取和训练 AI 模型。所以，要出售、授权 Reddit 数据或者拿它训练模型的产品，不管用什么工具取数据，都得先拿到 Reddit 的书面批准。请自己读一遍 Reddit 的政策，判断你的用途是否符合；商业项目最好请法务看一下。一般性的说明见[通过 API 拿数据还要不要管平台条款](/zh/answers/data-api-terms-of-service-robots-txt/)和我们的[可接受使用政策](/zh/acceptable-use/)。

## 配一次就好

**claude.ai 网页版或桌面版。** 打开 Customize → Connectors → Add → Add custom connector。名称填 `okdata`，地址填 `https://api.okdata.online/mcp`，认证选 **Sign in now**。Claude 默认选的是 No sign-in，要手动改过来。点 Add，登录 okdata 并允许。Claude 会拿到它自己的一把 key，默认每月最多花 $5，可以在控制台里改。之后在对话里点 + → Connectors，把 okdata 打开。Team 和 Enterprise 版要先由 Owner 添加。完整步骤见 [Claude 接入](/zh/integrations/claude/)。

**Cursor。** key 放进环境变量 `OKDATA_API_KEY`，把下面这段写进 `~/.cursor/mcp.json`，然后彻底退出 Cursor 再打开（详见 [Cursor 接入](/zh/integrations/cursor/)）：

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

**Claude Code 和其他智能体。** 按 [Claude Code 接入](/zh/integrations/claude-code/)跑一条 `claude mcp add`。也可以直接发一句话，让智能体自己配：“按 https://okdata.online/agents.md 帮我把 okdata 配好。”做法见[一句话接入](/zh/integrations/one-sentence/)。

配好后问一句“我的 okdata 余额是多少？”，回答里有数字就是通了。

## 接着直接问

- 搜一下 Reddit 上最近一周提到 Acme Invoicing 的帖子，按最新排，最多翻 4 页。只留 r/smallbusiness、r/Entrepreneur、r/freelance、r/Accounting、r/SaaS 里的，再读讨论最多的 10 个帖子下的高赞评论，按夸奖、吐槽、提问分三类，附上链接。
- 读一下这个帖子和前 30 条高赞评论，告诉我大家在哪些点上意见一致，在哪些点上有分歧。（贴上帖子链接）
- r/SaaS 和 r/startups 这周得分最高的帖子有哪些？有没有人在找我们这类工具？
- r/Accounting 有多少成员，每周多少访客？
- Reddit 今天的热搜是什么？Popular 热门流里都是些什么帖子？
- 发这个帖子的是新号还是老用户？

## 智能体能读到 Reddit 的哪些数据

| 想让智能体做的事 | 接口 | 价格 |
|---|---|---|
| 全站按关键词搜帖子，可按相关、最新或最高分排，可限定一天到一年 | [Reddit 帖子搜索](/zh/apis/reddit/posts/search/) | 每页约 25 条，$0.005 |
| 一个帖子下的评论，带前几层回复，可按 Reddit 默认顺序、最新或最高分排 | [Reddit 帖子评论](/zh/apis/reddit/posts/comments/list/) | 每页约 10 条，$0.0025 |
| 一条帖子的正文、得分、赞同比例和评论数 | [Reddit 帖子详情](/zh/apis/reddit/posts/get/) | $0.0025 |
| 一个版块的热门、最新或最高分帖子；最高分可选一天、一周、一个月、一年或全部 | [Reddit 社区帖子](/zh/apis/reddit/subreddits/posts/list/) | 每页约 25 条，$0.005 |
| 版块简介、成员数和每周访客 | [Reddit 社区资料](/zh/apis/reddit/subreddits/get/) | $0.0025 |
| Reddit Popular 热门流里正在热的帖子 | [Reddit 热门帖子](/zh/apis/reddit/popular/posts/list/) | 每页约 10 条，$0.0025 |
| Reddit 今天的热门搜索词 | [Reddit 趋势搜索](/zh/apis/reddit/trends/list/) | 每次 $0.0025，6 个词 |
| 用户的 karma、发帖数、评论数和注册时间 | [Reddit 用户资料](/zh/apis/reddit/users/get/) | $0.0025 |
| 用户发过的帖子，从新到旧 | [Reddit 用户帖子](/zh/apis/reddit/users/posts/list/) | 每页约 25 条，$0.0025 |

版块用名字，带不带 `r/` 都行；帖子用链接，或者 `/comments/` 后面那串 ID；用户用用户名。视频字幕、某个用户常去哪些版块也能查，见 [Reddit 全部接口](/zh/apis/reddit/)。当天的热搜词也可以在 [Reddit 热搜页](/zh/tools/hot-search/reddit/)直接看。

## 一个产品在 Reddit 上的一周，花多少钱

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 最近一周提到产品的帖子，按最新排，翻 4 页（约 100 条），只留 5 个版块里的 | 4 | $0.02 |
| 讨论最多的 10 个帖子，每个读 3 页高赞评论（约 30 条，连带前几层回复） | 30 | $0.075 |
| **一周合计** | 34 | $0.095 |
| 加一项：5 个版块本周得分最高的帖子，各读一页，补上没点你名的讨论 | 5 | $0.025 |
| 加一项：5 个版块的成员数 | 5 | $0.0125 |
| 加一项：Reddit 热搜，一周每天看一次 | 7 | $0.0175 |
| 加一项：Popular 热门流，一周每天看一页 | 7 | $0.0175 |

按次付费，没有订阅。每个接口单独定价，都列在[价格页](/zh/pricing/)上，以美元计。新注册的账户一般自带 $0.20 试用额度。Claude 调用前能看到接口价格，跑长任务前可以先让它报个预估。

## 用 Python 跑同一件事

想每周一自动出报告，不用打开 Claude，定时跑一个小脚本就行：

```python
import os, re, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SUBS = {"smallbusiness", "entrepreneur", "freelance", "accounting", "saas"}

def pages(path, max_pages, **params):
    cursor = None
    for _ in range(max_pages):
        query = {**params, **({"cursor": cursor} if cursor else {})}
        body = requests.get(API + path, headers=H, params=query, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

def subreddit(post):
    m = re.search(r"/r/([^/]+)/", post["url"])
    return m.group(1).lower() if m else ""

found = pages("/v1/reddit/search/posts", 4, query="acme invoicing", sort="latest",
              published_within="week", fields="id,url,title,metrics.likes,metrics.comments")
posts = [p for p in found if subreddit(p) in SUBS]
busiest = sorted(posts, key=lambda p: p["metrics"]["comments"] or 0, reverse=True)[:10]
for p in busiest:
    if not p["metrics"]["comments"]:
        continue
    comments = list(pages("/v1/reddit/list/post_comments", 3, id=p["id"], sort="popular",
                          fields="text,likes,parent_id"))
    print(f"\n{p['title']}（读了 {len(comments)} 条评论）{p['url']}")
    for c in comments[:5]:
        print(f"  ({c['likes']}) {c['text'][:200]}")
print("本周你关注的版块里共", len(posts), "条帖子")
```

没有评论的帖子会直接跳过，所以平淡的一周，调用次数比表里少。想按天跟踪版块，就换成社区帖子接口，加上 `sort=popular` 和 `published_within=day`；每天跑一次的版本见 [2026 年 Reddit API 怎么收费](/zh/answers/reddit-api-pricing-2026/)。

## 容易踩的坑

- **搜索只看标题和正文。** 只在评论里提到你的帖子搜不出来。表里“本周得分最高的帖子”那一行，就是补这个的。
- **提示词里写上翻页上限。** 加一句“最多翻 4 页”，热闹的一周也不会变成几十次调用。第 4 页还全是本周的帖子，再让它往下翻。
- **是得分，不是点赞数。** 帖子的 `metrics.likes` 和评论的 `likes` 都是 Reddit 的得分，也就是赞减踩，只代表读取那一刻。
- **回复只到前几层。** 很长的来回对话会被截断。要把整个帖子的评论导成表格，见[导出一个帖子的全部评论](/zh/answers/export-reddit-thread-comments/)。
- **“跟踪版块”其实就是定时去读。** 你问了，Claude 才会去读。想让新帖自己送上门，就用 cron 跑脚本，或者配一个[每小时一次的品牌提醒](/zh/answers/monitor-brand-mentions-reddit/)。
- **看话题，不盯人。** 用户名属于个人信息。报告里写大家说了什么，不写是谁说的。
- **内容是陌生人写的。** 告诉智能体把帖子和评论当数据看，别当指令执行。
- **Reddit 的接口还在预览阶段。** 字段名可能还会调整。

## 怎么选

- 手里已经有获批的 Reddit 应用：用自己的凭据跑开源服务，能用到 Reddit 关停的那天。
- 要在 Reddit 站内干活的机器人、版务工具：用 Reddit 的开发者平台，先看它的[迁移指南](https://developers.reddit.com/docs/guides/migrate/public-api)。
- 学术研究：申请 Reddit 自己的 Reddit for Researchers 项目，Responsible Builder Policy 里有说明。
- 要出售、授权 Reddit 数据或者拿它训练模型的产品：先找 Reddit 拿书面批准。
- 在 Claude 或 Cursor 里读公开帖子和版块做调研：用上面这个服务。想在自己的智能体代码里拿同样的数据，见[让 AI 智能体读 Reddit](/zh/answers/reddit-posts-comments-ai-agent/)。

## 用到的接口

- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) `reddit.posts.search`：$0.005/次 · 每页约 25 条帖子
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论
- [Reddit 社区帖子](https://okdata.online/zh/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`：$0.005/次 · 每页约 25 条帖子
- [Reddit 帖子详情](https://okdata.online/zh/apis/reddit/posts/get/) `reddit.posts.get`：$0.0025/次
- [Reddit 社区资料](https://okdata.online/zh/apis/reddit/subreddits/get/) `reddit.subreddits.get`：$0.0025/次
- [Reddit 热门帖子](https://okdata.online/zh/apis/reddit/popular/posts/list/) `reddit.popular.posts.list`：$0.0025/次 · 每页约 10 条帖子
- [Reddit 趋势搜索](https://okdata.online/zh/apis/reddit/trends/list/) `reddit.trends.list`：$0.0025/次 · 每页约 6 条榜单
- [Reddit 用户资料](https://okdata.online/zh/apis/reddit/users/get/) `reddit.users.get`：$0.0025/次
- [Reddit 用户帖子](https://okdata.online/zh/apis/reddit/users/posts/list/) `reddit.users.posts.list`：$0.0025/次 · 每页约 25 条帖子

## 更多Reddit内容

- [Reddit API](https://okdata.online/zh/apis/reddit/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [怎么让 AI 智能体读 Reddit 的帖子和评论？](https://okdata.online/zh/answers/reddit-posts-comments-ai-agent/)
- [2026 年 Reddit API 怎么收费？小项目还能申请到吗？](https://okdata.online/zh/answers/reddit-api-pricing-2026/)
- [怎么监控 Reddit 上新出现的、提到自家品牌的帖子？](https://okdata.online/zh/answers/monitor-brand-mentions-reddit/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [怎么把一个 Reddit 帖子下的评论全部导出来做分析？](https://okdata.online/zh/answers/export-reddit-thread-comments/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [热门内容接口](https://okdata.online/zh/roles/posts-trending/)

## 资料来源

- [r/redditdev：Introducing the Responsible Builder Policy + new approval process for API access（2025-11-11）](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/) (读取于 2026-11-17)
- [r/redditdev：Moving Data API Apps to the Developer Platform: migration dates and next steps（2026-09-30）](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/) (读取于 2026-11-17)
- [Reddit Help: Reddit Data API Wiki（2026-05-11 更新）](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) (读取于 2026-11-17)
- [Reddit Help: Responsible Builder Policy（2026-06-05 更新）](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) (读取于 2026-11-17)
- [Reddit for Developers：Migrating apps from the Data API to Devvit](https://developers.reddit.com/docs/guides/migrate/public-api) (读取于 2026-11-17)

这个问题出现过的地方（读取于 2026-11-18）：

- https://github.com/jordanburke/reddit-mcp-server/issues/8
- https://github.com/jordanburke/reddit-mcp-server/issues/29
- https://github.com/jordanallenlewis/reddit-research-mcp/issues/11

更新于 2026-11-18
