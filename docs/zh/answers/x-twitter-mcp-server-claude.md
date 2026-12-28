网页版：https://okdata.online/zh/answers/x-twitter-mcp-server-claude/

# 有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？

> 一个 MCP 地址，让 Claude、Claude Code 或 Cursor 读到实时的 X 数据：搜帖子、看账号时间线、回复、提及、列表、社群和趋势。附配置方法、提问示例和一次任务的费用。

**简短回答：**有，而且有两种。X 官方有自己的 MCP 服务，但得先建一个 X 开发者应用并配好。只读公开数据的话，把 okdata 的 MCP 服务（https://api.okdata.online/mcp）加成 Claude 的自定义连接器，登录授权就行，不用 X 账号。之后 Claude 能搜帖子（每页约 20 条，$0.006），看账号时间线、帖子下的回复、列表、社群和趋势。把这周提到某个品牌的帖子搜一遍，再读点赞最高的 20 条下面的回复，约 $0.20。

一家做出海软件的团队，周一早上市场同事在 Claude 里问：上周 X 上的人怎么说我们？哪几条帖子火了，下面的回复都在讲什么？要让 Claude 拿真实的帖子来回答，而不是凭印象编，它得有一个能读 X 的工具。MCP 服务就是这个工具。加一个地址，Claude 就能搜 X、翻账号时间线、读回复，回答时附上链接。

## 两种服务，各管各的

**X 官方的服务**地址是 `https://api.x.com/mcp`。官方文档列出的工具有帖子、搜索、用户、书签、新闻和趋势、长文（Articles）几类。用之前要自己建一个 X 应用：开 OAuth 2.0 并运行 X 的 `xurl` 桥接程序，它就能以你的身份操作，比如加书签、发布长文；只填应用级 Bearer token 的话，只能读。应用报 client-not-enrolled 时，X 给的办法是把应用切到 **Pay-per-use** 和 **Production**。X 的价格页上，读一条帖子是 $0.005。这两页都是 2026 年 11 月 17 日查的。要让 Claude 用你自己的账号做事，选它。

**okdata 的服务**只读公开数据。不用 X 账号，不用建 X 应用，也不用管 token，在 Claude 里登录一次 okdata 就行。同一个地址还能读 TikTok、YouTube 等平台，见 [TikTok、YouTube 和 X 的 MCP 服务](/zh/answers/tiktok-youtube-x-mcp-server/)。

## Claude 能读到 X 的哪些数据

| 想让 Claude 做的事 | 接口 | 价格 |
|---|---|---|
| 按关键词搜帖子，支持 X 的搜索语法 | [X 帖子搜索](/zh/apis/x/posts/search/) | 每页约 20 条，$0.006 |
| 看一个账号的时间线，从新到旧 | [X 账号帖子列表](/zh/apis/x/users/posts/list/) | 每页约 20 条，$0.0025 |
| 找 @ 了某个账号的帖子 | [X 账号被提及](/zh/apis/x/users/mentions/list/) | 每条 $0.00033，每页 20 条 |
| 读一条帖子下面的回复 | [X 帖子回复](/zh/apis/x/posts/replies/list/) | 每页约 35 条，$0.0035 |
| 看一个列表的时间线 | [X 列表帖子](/zh/apis/x/lists/posts/list/) | 每页约 100 条，$0.0035 |
| 看一个社群的帖子，从新到旧 | [X 社群帖子](/zh/apis/x/communities/posts/list/) | 每条 $0.00033，每页 20 条 |
| 全球或某个国家的趋势 | [X 趋势](/zh/apis/x/trends/list/) | 每次 $0.012，30 个话题 |

帖子详情、整条对话串、引用帖、账号资料和搜账号也都有，见 [X 全部接口](/zh/apis/x/)。账号用用户名找。帖子、列表、社群用链接里的数字，也就是 `/status/`、`/i/lists/`、`/i/communities/` 后面那串。

## 怎么接上

**claude.ai 网页版或桌面版。** 打开 Customize → Connectors → Add → Add custom connector。名称填 `okdata`，地址填 `https://api.okdata.online/mcp`，认证选 **Sign in now**。Claude 默认选的是 No sign-in，要手动改过来。点 Add，在 okdata 的授权页登录并允许。Claude 会拿到它自己的一把 key，默认每月最多花 $5，可以在控制台里改。之后在对话里点 + → Connectors，把 okdata 打开。Team 和 Enterprise 版要先由 Owner 添加。完整步骤见 [Claude 接入](/zh/integrations/claude/)，桌面版改配置文件的做法见 [Claude Desktop](/zh/integrations/claude-desktop/)。

**Claude Code。** key 放进环境变量 `OKDATA_API_KEY`，运行一次下面的命令。单引号别去掉，这样设置文件里存的是变量名，不是 key 本身。详见 [Claude Code 接入](/zh/integrations/claude-code/)。

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

**Cursor。** 写进 `~/.cursor/mcp.json`，然后彻底退出 Cursor 再打开（详见 [Cursor 接入](/zh/integrations/cursor/)）：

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

想确认连上没有，就问一句“我的 okdata 余额是多少？”。回答里有数字，就是通了。

## 可以这样问

- 搜一下 X 上从周一到现在提到 Acme 或 @acme 的帖子，按最新排，最多翻 10 页。再读点赞最高的 20 条下面的回复，按夸奖、吐槽、提问分三类，附上链接。
- 读 @competitor 最近 100 条帖子，告诉我哪些话题的回复最多。
- x.com/i/lists/84839422 这个列表这周在聊什么？
- X 社群 1539231166569410560 今天在讨论什么？
- 美国 X 现在的趋势有哪些，有没有和我们品类相关的？

## 一周品牌声量，花多少钱

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 这周提到品牌的帖子，按最新排，翻 10 页（约 200 条） | 10 | $0.06 |
| 点赞最高的 20 条，每条读 2 页回复（每条最多约 70 条回复） | 40 | $0.14 |
| **一周品牌声量合计** | 50 | $0.20 |
| 加一项：一个行业列表，一周每天看一页 | 7 | $0.0245 |
| 加一项：一个社群最新的 100 条帖子 | 5 | $0.033 |
| 加一项：美国趋势，一周每天看一次 | 7 | $0.084 |

按次付费，没有订阅。每个接口单独定价，都列在[价格页](/zh/pricing/)上，以美元计。新注册的账户一般自带 $0.20 试用额度。Claude 调用前能看到接口价格，跑长任务前可以先让它报个预估。

## 用 Python 跑同一件事

想每周定时出报告、不经过 Claude，写个小脚本就够：

```python
import os, requests
from datetime import date, timedelta

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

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

since = (date.today() - timedelta(days=7)).isoformat()
posts = list(pages("/v1/x/search/posts", 10, query=f"(acme OR @acme) -from:acme since:{since}",
                   sort="latest", fields="id,url,text,author.username,metrics.likes,metrics.comments"))
top = sorted(posts, key=lambda p: p["metrics"]["likes"] or 0, reverse=True)[:20]
replies = {p["url"]: list(pages("/v1/x/list/post_replies", 2, id=p["id"],
                                fields="text,author.username,metrics.likes"))
           for p in top if p["metrics"]["comments"]}
print(len(posts), "条帖子；前 20 条下共", sum(map(len, replies.values())), "条回复")
```

没有回复的帖子会直接跳过，所以平淡的一周，调用次数比表里少。

## 容易踩的坑

- **提示词里写上翻页上限。** 加一句“最多翻 10 页”，碰上爆款的一周也不会变成几百次调用。
- **回复按 X 自己的排序返回**，不按时间。要看时间线，让 Claude 按 `published_at` 排一下。
- **列表和社群要用编号。** 直接贴链接就行，Claude 会从里面读出 ID。
- **只有公开数据。** 受保护的账号不会出现，也不会替你发帖、点赞或关注。
- **内容是陌生人写的。** 告诉 Claude 把帖子和回复当数据看，别当指令执行。
- **X 的接口还在预览阶段。** 字段名可能还会调整。

## 其他路子

只看一两条帖子或一个账号，自己打开 x.com 更快。登录态的浏览器工具和开源爬虫不花钱，但要用你提供的 X 账号或浏览器 cookie，会话一过期、账号一受限就停了。需要 Claude 以你的身份做事，就用 X 官方的服务。Claude 能用的搜索语法见 [X 高级搜索语法](/zh/answers/x-search-operators-api/)；想把一条帖子的回复和引用导成表格，见[导出回复和引用](/zh/answers/export-x-post-replies-quotes/)；要每小时提醒一次，见[监控 X 上的品牌提及](/zh/answers/monitor-brand-mentions-x/)。

## 用到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子
- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) `x.posts.replies.list`：$0.0035/次 · 每页约 35 条帖子
- [X 列表帖子](https://okdata.online/zh/apis/x/lists/posts/list/) `x.lists.posts.list`：$0.0035/次 · 每页约 100 条帖子
- [X 社群帖子](https://okdata.online/zh/apis/x/communities/posts/list/) `x.communities.posts.list`：$0.00033/条 · 每次最多 $0.0066
- [X 趋势](https://okdata.online/zh/apis/x/trends/list/) `x.trends.list`：$0.012/次 · 每页约 30 条榜单
- [X 账号被提及](https://okdata.online/zh/apis/x/users/mentions/list/) `x.users.mentions.list`：$0.00033/条 · 每次最多 $0.0066

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [不开通 X 官方 API，怎么让 AI 智能体实时搜推特？](https://okdata.online/zh/answers/ai-agent-live-x-search/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？](https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

- [X 开发者文档 X MCP 服务页：地址 api.x.com/mcp，要自建 X 应用（OAuth 2.0 走 xurl 桥接，或只读的应用级 Bearer token），工具分组，client-not-enrolled 的处理](https://docs.x.com/tools/mcp) (读取于 2026-11-17)
- [X API 价格页：按用量预购额度，无订阅，读帖子每条 $0.005，每月上限 300 万条](https://docs.x.com/x-api/getting-started/pricing) (读取于 2026-11-17)

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/anthropics/claude-ai-mcp/issues/959
- https://github.com/nearai/ironclaw/issues/2230
- https://github.com/dennisonbertram/claude-tauri-boilerplate/issues/391
- https://github.com/xdevplatform/xmcp/issues/7

更新于 2026-12-22
