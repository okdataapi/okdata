网页版：https://okdata.online/zh/answers/ai-agent-read-tweet-from-link/

# Claude 或 AI 智能体怎么读取 x.com 推文链接的内容？

> X（推特）把大多数机器人挡在门外，Claude 联网打开 x.com 链接经常失败。给智能体一个按链接取推文正文、媒体和互动数据的工具：费用和代码。

**简短回答：**别让智能体去打开 x.com 网页，给它一个按链接取帖子的工具：okdata 的 X 帖子详情收 x.com 或 twitter.com 的帖子链接，返回正文、媒体、浏览、点赞、转发和回复数，每次 $0.0025。再查作者资料多花 $0.0025，全程不需要 X 账号，也不用申请开发者应用。

你在 Claude Code 里贴了三条发布会帖子的链接，问大家在说什么、这几个账号是什么来头。网页抓取工具拿回来的不是登录墙就是一页空壳脚本，或者干脆说打不开，因为 x.com 对没登录的访客几乎什么都不给看。社区里常见的做法是写个脚本，借第三方镜像站转一道，镜像站一挂，脚本也跟着挂。更稳的办法，是给智能体一个工具：收链接，直接返回帖子数据。

## 两个接口就够

- [X 帖子详情](/zh/apis/x/posts/get/)：传 `url`（x.com 或 twitter.com 的帖子链接）或 `id`，返回正文、媒体、浏览、点赞、转发、回复数、语言、时间和作者。
- [X 账号信息](/zh/apis/x/users/get/)：传用户名，返回粉丝数、关注数、发帖数、简介和认证情况。「这人是谁」通常看这些就够了。

接好 [MCP 服务](/zh/mcp/)之后，在项目的 CLAUDE.md 里加一行，免得智能体每次先去试浏览器：

```text
遇到 x.com 或 twitter.com 链接，不要用 WebFetch。用 okdata 的 call 工具，endpoint 填 x.posts.get，params 填 {"url": "<链接>"}；查作者用 x.users.get，params 填 {"username": "<用户名>"}。
```

不用 MCP 客户端的话，一个链接就是一次 HTTP 调用：

```python
import os
import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def read_post(link):
    body = requests.get(API + "/v1/x/get/post", headers=H, params={"url": link}, timeout=60).json()
    if body["code"] != "ok":
        return {"link": link, "error": body["code"], "message": body["message"]}
    post = body["data"]["item"]
    return {"text": post["text"], "author": post["author"]["username"],
            "likes": post["metrics"]["likes"], "views": post["metrics"]["views"],
            "published_at": post["published_at"]}

print(read_post("https://x.com/user/status/1850000000000000000"))
```

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一条帖子 | 1 | $0.0025 |
| 一条帖子加作者资料 | 2 | $0.005 |
| 3 条帖子加 3 个作者 | 6 | $0.015 |
| 表格里的 1,000 个链接 | 1,000 | $2.50 |

## 注意事项

- 一个串推（thread）是好几条帖子，一个链接只对应其中一条。要么逐条取，要么用 [X 帖子搜索](/zh/apis/x/posts/search/)搜 `from:用户名`，一页拿到作者最近发的内容。
- 返回的是回复数，不是回复内容。
- 已删除的帖子和锁了推的账号返回 `not_found`，这次调用照常计费。
- 老帖子的浏览数可能为空，哪些字段为空、为什么，`meta.unavailable` 里都写着。
- 只能取公开帖子。

## 其他路子

如果你还要发帖、回复，或者公司要求用有官方条款背书的数据源，X 官方 API 是对的选择，需要开发者账号，费用由 X 收取。借镜像站的脚本免费，自己用没问题，只是要接受它哪天说停就停。只看一条的话，把正文复制进对话框依然好用。

## 用到的接口

- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.users.get`：$0.0025/条 · 每次最多 $0.25

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [X 的用户 ID 和 @用户名，数据库里该存哪个？](https://okdata.online/zh/answers/x-user-id-vs-handle/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [X 趋势：今日榜单](https://okdata.online/zh/tools/hot-search/x/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://gist.github.com/marckohlbrugge/93bcf631c3317e793f0295e6155e6e7f
- https://playbooks.com/skills/daymade/claude-code-skills/twitter-reader

更新于 2026-11-12
