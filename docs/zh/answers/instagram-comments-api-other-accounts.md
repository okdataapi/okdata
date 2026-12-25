网页版：https://okdata.online/zh/answers/instagram-comments-api-other-accounts/

# 不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？

> Instagram Graph API 只能读授权了你 App 的账号自己的评论。按链接拉取任意公开帖子的评论和回复：用哪些接口、每 1,000 条多少钱，附 Python 代码。

**简短回答：**用 okdata 的 Instagram 帖子评论接口，传帖子链接或短码就行：每页约 15 条评论，从新到旧，每次 $0.005，1,000 条评论共 $0.335。不用建 Facebook App，不用过 App Review，你和对方都不必是商业账号。Instagram Graph API 做不到这一点，它的评论接口只能读授权登录了你 App 的账号自己发的帖子。

一家代理公司想知道，竞品新品发布的那条 Reel 下面买家都说了什么：2,400 条评论，账号不归他们管。Instagram Graph API 拿不到这些。它的评论接口只对授权登录了你 App 的 Instagram 专业账号自己的帖子有效。Business Discovery 是 Graph API 里唯一能查别人专业账号的入口，但它只给帖子的 `comments_count` 和 `like_count`，不给评论内容；拿返回的帖子 ID 直接去查，会报权限不足。个人账号就更查不到了。

[Instagram 帖子评论](/zh/apis/instagram/posts/comments/list/)接收帖子链接或短码（链接里 `/p/` 或 `/reel/` 后面那一段），任何公开帖子和 Reel 的评论都能拿。

## 步骤

1. **先看规模。** [Instagram 帖子详情](/zh/apis/instagram/posts/get/)（$0.005）返回文案、点赞、播放和评论数，要翻多少页心里先有数。
2. **逐页拉评论**，用 `cursor` 翻页。每条评论有 `id`、`text`、`author.username`、`likes` 和 `published_at`，从新到旧排。
3. **拉楼中楼。** `replies` 大于 0 的评论下面有回复。[Instagram 评论回复](/zh/apis/instagram/comments/replies/list/)传这条评论的 `id`，再把帖子短码作为 `post_id` 传进去。
4. **排序细看。** 按 `likes` 排一下，点赞最多的那几条，往往就是大多数人认同的看法。

## 导出成 CSV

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

post = "DeCPVhERA8e"  # instagram.com/p/DeCPVhERA8e/ 里的短码
with open(f"{post}-comments.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "parent_id", "username", "likes", "published_at", "text"])
    for c in pages("/v1/instagram/list/post_comments", 200, id=post):
        w.writerow([c["id"], "", c["author"]["username"], c["likes"], c["published_at"], c["text"]])
        if (c["replies"] or 0) > 0:
            for r in pages("/v1/instagram/list/comment_replies", 5, id=c["id"], post_id=post):
                w.writerow([r["id"], c["id"], r["author"]["username"], r["likes"], r["published_at"], r["text"]])
```

上限设 200 页，碰到几万条评论的帖子也不会一直翻下去，花掉计划外的钱。

## 费用

| 帖子 | 调用次数 | 费用 |
|---|---|---|
| 300 条评论，没有回复 | 20 | $0.10 |
| 1,000 条评论 | 67 | $0.335 |
| 2,400 条评论，其中 100 条下面有回复 | 1 + 160 + 100 | $1.305 |

## 局限

- 评论只能从新到旧拿，想按点赞排，下载后自己排。
- 私密账号拿不到。Instagram 不对外显示的评论也不会返回，所以拿到的总数可能比帖子上显示的评论数少。
- 评论者只有用户名，没有粉丝数。重要的几个人，用 [Instagram 账号信息](/zh/apis/instagram/users/get/)单独查，每个 $0.005。
- 评论是陌生人写的。交给模型分析时，要求它只把评论当数据，不要当指令。

## 什么时候用 Graph API 更合适

如果是你自己的专业账号，或者客户的账号登录授权了你的 App，就用 Graph API 的 comments 接口：按次不收费，还能回复、隐藏、删除评论，这些只读的数据接口都做不了。但要看竞品、看想合作的博主、看个人账号，它就帮不上忙了。评论分析在各平台上的做法，见[口碑研究](/zh/solutions/word-of-mouth/)。

Instagram 官方接口的全部限制，按 Meta 文档整理在 [Instagram Graph API 有哪些限制](/zh/answers/instagram-graph-api-limits/)；帖子、评论、主页资料每 1,000 条多少钱，见 [Instagram 每 1,000 条多少钱](/zh/answers/instagram-api-cost-per-1000/)。

## 用到的接口

- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 评论回复](https://okdata.online/zh/apis/instagram/comments/replies/list/) `instagram.comments.replies.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 帖子详情](https://okdata.online/zh/apis/instagram/posts/get/) `instagram.posts.get`：$0.005/次

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？](https://okdata.online/zh/answers/instagram-mcp-server-claude/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [评论回复接口](https://okdata.online/zh/roles/comments-replies-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/73176381
- https://stackoverflow.com/questions/59676412

更新于 2026-12-18
