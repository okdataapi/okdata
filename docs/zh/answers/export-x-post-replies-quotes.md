网页版：https://okdata.online/zh/answers/export-x-post-replies-quotes/

# 怎么拿到一条推文下面的全部回复和引用？

> 按帖子 ID 把一条 X（推特）帖子下的回复和引用帖全部导出成 CSV：用哪些接口、每行有什么、800 条回复要多少钱、Python 代码，以及 X 官方 API 用 conversation_id 的做法。

**简短回答：**用 okdata 的 X 帖子回复接口按帖子 ID 翻页拿回复（每页约 35 条，$0.0035），再用 X 帖子引用接口拿引用了它的帖子（每条 $0.00033，每页 20 条，一页最多 $0.0066）。800 条回复加 150 条引用，大约 $0.1333。X 官方 API 里，回复要用 conversation_id 搜索（最近搜索只覆盖 7 天），引用走 quote_tweets 接口，每读一条帖子 0.005 美元。

一个耳机品牌在 X 上发了新品帖，两天里来了 800 条回复、150 条引用。公关团队想把这些都放进一张表，逐条标上是夸、是骂还是提问，还想知道哪几条引用传得最远。在 X 上，回复和引用是两回事：回复挂在帖子下面的讨论串里；引用是一条新帖子，把原帖嵌进去，写给引用者自己的粉丝看，和回复分开列。

## 用到的接口

三个接口都传帖子 ID，也就是链接里 `/status/` 后面那串数字。

- [X 帖子详情](/zh/apis/x/posts/get/)（$0.0025）：帖子正文、浏览、点赞、转发，回复数在 `metrics.comments` 里，先看看大概要翻多少页。
- [X 帖子回复](/zh/apis/x/posts/replies/list/)：按 X 自己的排序返回回复，每页约 35 条，按页收费。每条回复都是一条帖子，有 `text`、`author.username`、`published_at`、`metrics.views`、`metrics.likes` 和它自己的回复数。原作者在下面的追加说明也在其中。
- [X 帖子引用](/zh/apis/x/posts/quotes/list/)：引用了这条帖子的帖子，`sort=latest` 按最新、`sort=popular` 按最热，每页 20 条，按返回的条数收费。每条有引用者加的话、引用者的用户名和粉丝数，以及这条引用自己的浏览和点赞。

回复下面还有回复（`metrics.comments` 大于 0）的，把这条回复的 `id` 再传给 X 帖子回复接口，就能拿到下一层。

## 一起导出到一个 CSV

```python
import csv, os, requests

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

post = "2120216592395174382"  # 帖子链接里 /status/ 后面的数字
with open(f"{post}-reactions.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["kind", "id", "username", "followers", "views", "likes", "replies", "published_at", "text"])
    for r in pages("/v1/x/list/post_replies", 40, id=post):
        w.writerow(["reply", r["id"], r["author"]["username"], "", r["metrics"]["views"],
                    r["metrics"]["likes"], r["metrics"]["comments"], r["published_at"], r["text"]])
    for q in pages("/v1/x/list/post_quotes", 20, id=post, sort="popular"):
        w.writerow(["quote", q["id"], q["author"]["username"], q["author"]["followers"],
                    q["metrics"]["views"], q["metrics"]["likes"], q["metrics"]["comments"],
                    q["published_at"], q["text"]])
```

设了翻页上限，碰上爆款帖也不会一直翻下去，花掉计划外的钱。引用那几行按 `followers` 或 `views` 排一下，就能看出是哪些引用把帖子带到了新的人群里。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 帖子详情，先估算规模 | 1 | $0.0025 |
| 800 条回复 | 约 23 页 | $0.0805 |
| 150 条引用 | 8 页 | 最多 $0.0528 |
| 1,000 条回复 | 29 | $0.1015 |
| 1,000 条引用 | 50 | $0.33 |

引用按每页实际返回的条数收费，每条 $0.00033，最后一页只有 10 条的话，只收满页的一半。调用失败的话，只要请求到了平台，也按一条计费。

## 局限

- **回复按 X 的排序返回**，不是按时间。要看时间线，自己按 `published_at` 排。
- **回复者没有粉丝数。** 重要的几个人，用 [X 账号信息](/zh/apis/x/users/get/)单独查，每个 $0.0025。
- **总数可能对不上**帖子上显示的数字。受保护账号的回复和引用、之后被删掉的帖子，都不会列出来。
- **内容来自陌生人。** 交给模型分析时，要求它只把这些内容当数据，不要当指令。

## X 官方 API

X 文档里拿回复的办法，是用 `conversation_id:` 搜索，回复和回复下面的回复都会返回。最近搜索只覆盖最近 7 天，每次最多 100 条，所有开发者都能用；更早的讨论要用全量历史搜索，只对按量付费和企业版客户开放。引用有单独的接口 `GET /2/tweets/{id}/quote_tweets`，每页 10 到 100 条。按量付费下每读一条帖子 0.005 美元，950 条回复和引用就是 4.75 美元；同一个 UTC 自然日里已经付过费的帖子不重复收费。已经有 X 开发者账号，或者想一次查询就拿到多层回复，用官方的就好。不止一条帖子的品牌监测，见[监控 X 上的品牌提及](/zh/answers/monitor-brand-mentions-x/)和[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) `x.posts.replies.list`：$0.0035/次 · 每页约 35 条帖子
- [X 帖子引用](https://okdata.online/zh/apis/x/posts/quotes/list/) `x.posts.quotes.list`：$0.00033/条 · 每次最多 $0.0066
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [X 趋势：今日榜单](https://okdata.online/zh/tools/hot-search/x/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/2693553
- https://stackoverflow.com/questions/31373259
- https://stackoverflow.com/questions/70511144

更新于 2026-11-15
