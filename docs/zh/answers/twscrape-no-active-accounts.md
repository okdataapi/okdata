网页版：https://okdata.online/zh/answers/twscrape-no-active-accounts/

# twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？

> 用一个 API key 替代 twscrape 的账号池：search、user_tweets、user_by_login 分别对应哪个 X 接口，每页多少钱，以及哪些事 twscrape 仍然更合适。

**简短回答：**把账号池换成 API key。okdata 的 X 帖子搜索（每页约 20 条，$0.006）替代 twscrape 的 search，X 账号帖子列表（每页 $0.0025）替代 user_tweets，不用登录 X、不用 Cookie 和代理。搜索拿 1,000 条帖子共 $0.30。

很常见的情况：每晚用 twscrape 跑 40 个关键词，X 锁了两个号，剩下的号又撞上频率限制，日志最后一行是 No active accounts。再买号、再加代理，能撑几个星期。如果任务只是读公开的帖子和账号信息，可以把账号池整个拿掉，改用 API key 调接口。你这边没有任何账号登录 X，也就没有号可以被锁。

## 方法对照

| twscrape | okdata 接口 | 价格 |
|---|---|---|
| `api.search(query)` | [X 帖子搜索](/zh/apis/x/posts/search/) | 每页 $0.006 |
| `api.user_tweets(uid)` | [X 账号帖子列表](/zh/apis/x/users/posts/list/) | 每页 $0.0025 |
| `api.user_by_login(login)` | [X 账号信息](/zh/apis/x/users/get/) | $0.0025 |
| `api.tweet_details(id)` | [X 帖子详情](/zh/apis/x/posts/get/) | $0.0025 |

搜索的 query 和你在 X 搜索框里输入的一样，高级语法照常可用，`sort` 选 `latest` 或 `top`。账号相关的接口传用户名，不传数字 ID。

## 把搜索循环改过来

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(query, pages=5):
    cursor, posts = None, []
    for _ in range(pages):
        params = {"query": query, "sort": "latest"}
        if cursor:
            params["cursor"] = cursor
        body = requests.get(f"{API}/x/posts/search", headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        posts += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return posts

for p in search('"向量数据库" -filter:replies lang:zh'):
    print(p["published_at"], p["author"]["username"], p["metrics"]["likes"], p["text"][:80])
```

每条帖子带 `text`、`published_at`、`url`、`lang`，作者信息里有粉丝数，`metrics` 里有浏览、点赞、回复（`comments`）、转发和书签（`favorites`）。

## 每晚跑一次要多少钱

40 个关键词各翻 3 页，一晚 120 次调用，$0.72；按 30 天算一个月约 $21.60。每页单独计费，请求到了平台的失败调用也算一页；遇到 `rate_limited`，返回里会告诉你等几秒再试。重试规则见[错误说明](/zh/docs/errors/)。

## 换过来之后少了什么

- 点赞人列表接口目录里没有，twscrape 能拿，前提是账号一直活着。
- 回复按帖子取：[X 帖子回复](/zh/apis/x/posts/replies/list/)一页返回一条帖子下面约 35 条回复，每页 $0.0035。想看某个账号收到的所有回复，还是用 `to:用户名` 搜索，一页一页翻。
- 能看到的范围和 X 对未登录公众展示的一致：受保护账号和已删除的帖子都拿不到。

如果你需要关注关系这类图数据，或者每天的量特别大，节奏控制得当的 twscrape 账号池或者 X 官方 API 依然更合适。只是跟关键词、跟账号的话，一个 key 要省心得多。完整的口碑监测流程见[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.users.get`：$0.0025/条 · 每次最多 $0.25
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次
- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) `x.posts.replies.list`：$0.0035/次 · 每页约 35 条帖子

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [怎么拿到一个推特账号发过的所有推文？](https://okdata.online/zh/answers/get-all-tweets-from-account/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/vladkens/twscrape/issues/207
- https://github.com/vladkens/twscrape/issues/228
- https://github.com/vladkens/twscrape/issues/274

更新于 2026-12-12
