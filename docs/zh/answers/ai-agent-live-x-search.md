网页版：https://okdata.online/zh/answers/ai-agent-live-x-search/

# 不开通 X 官方 API，怎么让 AI 智能体实时搜推特？

> 让智能体按 from:、lang: 等语法搜 X（推特）、看指定账号最新帖子和各国趋势，按调用付费，不需要 X 开发者账号。费用和代码。

**简短回答：**给智能体一个按次付费的 X 搜索工具：okdata 的 X 帖子搜索支持和 X 搜索框一样的语法（引号精确匹配、from:、lang:），每次返回约 20 条，$0.006，折合每 1,000 条 $0.30。看某个账号的最新帖子每页 $0.0025，查某国趋势每次 $0.012。

一家做开发者工具的出海团队周二发布新版本，想要一个智能体：每小时去 X 上看一眼，挑出值得回应的帖子，附一句理由发到 Slack。它需要实时搜索，需要能看几个关键账号说了什么，还不能靠把机器人账号登录进 X。三个接口就够了，而且按次计费，没什么动静的那一小时，只花一次调用的钱。

## 给智能体的三个工具

- [X 帖子搜索](/zh/apis/x/posts/search/)：直接用 X 自己的搜索语法，比如 `"你的产品" -from:你的账号 lang:zh`，可按 `latest`（最新）或 `top`（热门）排序。每次调用一页，约 20 条。
- [X 账号帖子列表](/zh/apis/x/users/posts/list/)：按用户名取某个账号的帖子，从新到旧。适合「这 30 个人这周说了什么」。
- [X 趋势](/zh/apis/x/trends/list/)：全球趋势，或者某个国家的趋势（`country=US`、`JP` 等）。

接上 [MCP 服务](/zh/mcp/)，智能体会自己找到并调用这些接口。做成定时任务的话，就是一个很短的循环：

```python
import json, os, pathlib
import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SEEN = pathlib.Path("seen_ids.json")

seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
params = {"query": '"acme cli" -from:acme_dev', "sort": "latest",
          "fields": "id,url,text,published_at,metrics.likes,author.username,author.followers"}
body = requests.get(API + "/v1/x/search/posts", headers=H, params=params, timeout=60).json()
if body["code"] != "ok":
    raise SystemExit(f"{body['code']}: {body['message']}")

new = [p for p in body["data"]["items"] if p["id"] not in seen]
SEEN.write_text(json.dumps(sorted(seen | {p["id"] for p in new})))
print(f"{len(new)} 条新帖子待智能体筛选")  # 把 new 交给你的模型
```

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 每小时搜一页，跑 30 天 | 720 | $4.32 |
| 搜索拿 1,000 条帖子 | 50 | $0.30 |
| 50 个账号的最新帖子，每天一次，30 天 | 1,500 | $3.75 |
| 3 个国家的趋势，每天一次，30 天 | 90 | $1.08 |

## 注意事项

- 每翻一页单独计费。在工具说明里写清上限（比如「最多翻 3 页」），代码里再卡一道。
- 只能搜到公开帖子。锁推账号看不到，依赖登录用户关系的语法（比如 `filter:follows`）在这里没有意义。
- `top` 和 `latest` 返回的结果不一样。做监控用 `latest`，研究什么内容最受欢迎用 `top`。
- 短时间调用太密可能收到 `rate_limited`，按返回的秒数等一等，再用同一个 Idempotency-Key 重试。
- 帖子是陌生人写的，智能体判断要不要上报时，只能把它当数据看。

## 其他选择

如果智能体还要发帖、回复，就用 X 官方 API。它需要开发者账号，费用由 X 直接收取，但这是官方认可的写入方式。twscrape 这类开源工具免费，靠你自己提供的 X 账号跑，账号隔三差五会被锁：自己玩玩可以，团队依赖的告警就很折磨人。跨平台监控提及的做法，见[口碑分析方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子
- [X 趋势](https://okdata.online/zh/apis/x/trends/list/) `x.trends.list`：$0.012/次 · 每页约 30 条榜单

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？](https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.indiehackers.com/post/the-hidden-line-item-in-your-ai-side-project-x-data-450f851361
- https://github.com/vladkens/twscrape/issues/251

更新于 2026-11-12
