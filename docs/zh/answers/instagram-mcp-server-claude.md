网页版：https://okdata.online/zh/answers/instagram-mcp-server-claude/

# 有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？

> 一个 MCP 地址，让 Claude、Claude Code 或 Cursor 读到实时的 Instagram 数据：账号主页、帖子和 Reels、评论、话题帖子、Reel 口播文字。附配置方法、提问示例和一次任务的费用。

**简短回答：**有。想读任意公开账号，把 okdata 的 MCP 服务（https://api.okdata.online/mcp）加成 Claude 的自定义连接器，登录一次就行；用 Cursor 的话，连同 key 写进 mcp.json。之后 Claude 能看账号主页、账号的帖子或只看 Reels（每页 12 条，$0.005）、帖子下的评论、话题帖子，还能读出 Reel 里说了什么。基于 Meta 官方 API 的开源服务要先建 Meta 应用，适合管自己的专业账号；别人的账号，官方的 Business Discovery 只给数字，不给评论内容。5 个竞品各自最近 30 条 Reels，再加播放最高的 10 条的评论和口播文字，约 $0.325。

一个做护肤品出海的运营，周一早上在 Claude 里问：五个主要竞品这个月发了哪些 Reels？哪几条爆了？开头几秒说的是什么？评论区的人都在问什么？要让 Claude 拿真实的视频和评论来回答，而不是凭印象编，它得有一个能读 Instagram 的工具。MCP 服务就是这个工具。接一次，之后直接用大白话问，Claude 自己去取 Reels、评论和口播文字，回答时附上链接。

## 两类 Instagram MCP 服务

**okdata 的服务**读任意公开账号的公开数据，个人账号也行。不用建 Meta 应用，不用登录 Instagram，也不用管 token，在 Claude 里登录一次 okdata 就够了。同一个地址还能读 TikTok、YouTube、X、Reddit 和亚马逊。X 那边见 [X 的 MCP 服务](/zh/answers/x-twitter-mcp-server-claude/)，视频平台见 [TikTok、YouTube 和 X 的 MCP 服务](/zh/answers/tiktok-youtube-x-mcp-server/)。

**基于 Meta 官方 API 的服务**多是开源项目，要用你自己的 Meta 开发者应用和 Instagram 专业账号跑起来。它们适合管自己的账号：发帖、看数据、回复自己帖子下的评论。官方 API 管不到的，它们也管不到。下面几条都出自 Meta 开发者文档，2026 年 11 月 18 日查的：

- [平台概览](https://developers.facebook.com/docs/instagram-platform/overview/)写的是面向专业账号（商家和创作者）的 API。应用要服务不归你管的账号，得拿到 Advanced Access，这要过 App Review 和企业验证。
- [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) 是读别的专业账号的入口，能拿到粉丝数、帖子数，以及每条帖子的 `comments_count`、`like_count`、`view_count`。但直接请求其中某条帖子会因为权限不足失败，所以评论内容拿不到。
- [Comment Moderation](https://developers.facebook.com/docs/instagram-platform/comment-moderation/) 读的是你的应用用户自己的帖子下的评论。
- [Hashtag Search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) 要为 Instagram Public Content Access 过 App Review，每个账号在任意连续 7 天里最多查 30 个不同的话题。

## 先接上

**claude.ai 网页版或桌面版。** 打开 Customize → Connectors → Add → Add custom connector。名称填 `okdata`，地址填 `https://api.okdata.online/mcp`，认证选 **Sign in now**。Claude 默认选的是 No sign-in，要手动改过来。点 Add，在 okdata 的授权页登录并允许。Claude 会拿到它自己的一把 key，默认每月最多花 $5，可以在控制台里改。之后在对话里点 + → Connectors，把 okdata 打开。Team 和 Enterprise 版要先由 Owner 添加。完整步骤见 [Claude 接入](/zh/integrations/claude/)。

**Claude Code。** key 放进环境变量 `OKDATA_API_KEY`，运行一次下面的命令。单引号别去掉，这样设置文件里存的是变量名，不是 key 本身。详见 [Claude Code 接入](/zh/integrations/claude-code/)。

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

**Cursor。** 写进 `~/.cursor/mcp.json`，彻底退出 Cursor 再打开。在 **Customize** 里能看到 `okdata` 和六个工具，就是加上了（详见 [Cursor 接入](/zh/integrations/cursor/)）：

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

**能上网的 agent**，比如 Claude Code、Cursor 的 agent、Codex，也可以发[一句话](/zh/integrations/one-sentence/)让它照着 [agents.md](/agents.md) 自己配好。

想确认连上没有，就问一句“我的 okdata 余额是多少？”。回答里有数字，就是通了。

## Claude 能读到 Instagram 的哪些数据

| 想让 Claude 做的事 | 接口 | 价格 |
|---|---|---|
| 看一个账号的帖子，从新到旧，也可以只看 Reels | [Instagram 账号帖子](/zh/apis/instagram/users/posts/list/) | 每页 12 条，$0.005 |
| 粉丝数、关注数、帖子数、简介、主页链接 | [Instagram 账号信息](/zh/apis/instagram/users/get/) | 每个账号 $0.005 |
| 按链接看一条帖子或 Reel：文案、点赞、评论数、播放 | [Instagram 帖子详情](/zh/apis/instagram/posts/get/) | 每条 $0.005 |
| 帖子或 Reel 下的评论，从新到旧 | [Instagram 帖子评论](/zh/apis/instagram/posts/comments/list/) | 每页约 15 条，$0.005 |
| 某条评论下的回复 | [Instagram 评论回复](/zh/apis/instagram/comments/replies/list/) | 每页约 15 条，$0.005 |
| 某个话题下的公开帖子 | [Instagram 话题帖子](/zh/apis/instagram/hashtags/posts/list/) | 每页约 10 条，$0.005 |
| Reel 里说了什么，带时间戳 | [Instagram 视频字幕](/zh/apis/instagram/posts/transcript/get/) | 每条 $0.005 |
| 按名字或关键词找账号 | [Instagram 账号搜索](/zh/apis/instagram/users/search/) | 每次 $0.0025，约 20 个账号 |

账号用用户名找，带不带 @ 都行。帖子和 Reel 用短码，也就是链接里 `/p/` 或 `/reel/` 后面那一段，直接贴链接也可以。所有接口见 [Instagram 全部接口](/zh/apis/instagram/)。

## 可以这样问

- 读 @rival_one、@rival_two、@rival_three、@rival_four、@rival_five 最近 30 条 Reels，每个账号最多翻 3 页。按播放排序，再读前 10 条下面最新的 60 条评论，按夸奖、吐槽、提问分三类，附上链接。
- 这条 Reel 开头五秒说了什么？结尾让观众做什么？instagram.com/reel/DeCPVhERA8e/
- 查一下这 40 个账号的粉丝数，私密账号标出来。
- #homebarista 和 #pourover 各翻 5 页，列出两个话题下都出现过的账号。
- 找到 Acme Coffee 的 Instagram 账号，看看最近 12 条帖子里哪条评论最多。

## 一次竞品 Reels 复盘，花多少钱

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 5 个账号各取最近 30 条 Reels，每个翻 3 页（每页 12 条） | 15 | $0.075 |
| 播放最高的 10 条，每条读 4 页评论（每条约 60 条最新评论） | 40 | $0.20 |
| 这 10 条 Reels 的口播文字 | 10 | $0.05 |
| **竞品 Reels 复盘合计** | 65 | $0.325 |
| 加一项：5 个账号的主页，用来算互动率 | 5 | $0.025 |
| 加一项：点赞最高的 20 条评论下的回复 | 20 | $0.10 |
| 加一项：3 个话题，每个翻 5 页 | 15 | $0.075 |
| 加一项：每周复盘一次，做一个月 | 260 | $1.30 |

按次付费，没有订阅。每个接口单独定价，都列在[价格页](/zh/pricing/)上，以美元计。新注册的账户一般自带 $0.20 试用额度。Claude 调用前能看到接口价格，跑长任务前可以先让它报个预估。

## 用 Python 跑同一件事

想每周定时出报告、不经过 Claude，写个小脚本就够：

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=120).json()
    if body["code"] not in ("ok", "not_found"):
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

def pages(path, max_pages, **params):
    cursor = None
    for _ in range(max_pages):
        body = get(path, **params, **({"cursor": cursor} if cursor else {}))
        if body["code"] != "ok":
            return
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

HANDLES = ["rival_one", "rival_two", "rival_three", "rival_four", "rival_five"]
reels = [dict(r, handle=h) for h in HANDLES
         for r in list(pages("/v1/instagram/list/user_posts", 3, username=h, type="reel"))[:30]]
top = sorted(reels, key=lambda r: r["metrics"]["views"] or 0, reverse=True)[:10]
for r in top:
    comments = list(pages("/v1/instagram/list/post_comments", 4, id=r["id"]))
    said = get("/v1/instagram/get/post_transcript", id=r["id"])
    speech = said["data"]["item"]["text"] if said["code"] == "ok" else "（没有口播）"
    print(r["handle"], r["url"], r["metrics"]["views"], "次播放，读了", len(comments), "条评论")
    print("   口播：", speech[:200])
```

只有音乐、没人说话的 Reel 没有文字稿，脚本会打印“没有口播”。

## 容易踩的坑

- **提示词里写上翻页上限。** 评论每页约 15 条，从新到旧，一条有 6,000 条评论的 Reel 就是 400 页（$2.00）。加一句“最多翻 4 页”，碰上一条爆款也不会把预算吃光。
- **要说清楚只看 Reels。** 不说的话，账号帖子里图片、轮播和 Reels 是混在一起的。
- **话题帖子是抽样。** 按搜索引擎收录的顺序返回，不是话题下的全部帖子，也不按时间排。详见[话题帖子那篇](/zh/answers/instagram-hashtag-posts-api/)。
- **口播文字只支持两分钟以内的 Reel**，只认说的话，画面上的字读不出来。
- **账号搜索不带粉丝数**，也没有下一页。搜到用户名以后，再查主页。
- **只有公开数据。** 私密账号什么都拿不到，也不会替你发帖、点赞、评论或发私信。
- **内容是陌生人写的。** 告诉 Claude 把文案、评论和口播文字当数据看，别当指令执行。
- **Instagram 接口还在预览阶段。** 字段名可能还会调整。

## 其他路子

管自己的专业账号，用 Meta 官方 API 或基于它的开源服务更合适：能发帖、回复和隐藏评论、看后台数据，这些只读服务做不了。登录态的浏览器工具和开源爬虫不花钱，但要用你提供的 Instagram 账号或浏览器 cookie，会话一过期、账号一受限就停了。只看一两条 Reel 的话，自己打开 Instagram 更快。

这次任务里的每一块都有单独的解答：[读不归你管的账号的评论](/zh/answers/instagram-comments-api-other-accounts/)、[查粉丝数](/zh/answers/instagram-follower-count-api/)、[话题帖子](/zh/answers/instagram-hashtag-posts-api/)、[Reel 转文字](/zh/answers/instagram-reel-transcript-api/)、[按细分领域找博主](/zh/answers/find-instagram-creators-by-niche/)。想在 Cursor 里同时查 TikTok、Instagram 和 Reddit，见 [Cursor 的 MCP 服务](/zh/answers/cursor-mcp-tiktok-instagram-reddit/)。

## 用到的接口

- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) `instagram.users.posts.list`：$0.005/次 · 每页约 12 条帖子
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 视频字幕](https://okdata.online/zh/apis/instagram/posts/transcript/get/) `instagram.posts.transcript.get`：$0.005/次
- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) `instagram.users.get`：$0.005/次
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Instagram 帖子详情](https://okdata.online/zh/apis/instagram/posts/get/) `instagram.posts.get`：$0.005/次
- [Instagram 评论回复](https://okdata.online/zh/apis/instagram/comments/replies/list/) `instagram.comments.replies.list`：$0.005/次 · 每页约 15 条评论
- [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/) `instagram.users.search`：$0.0025/次 · 每页约 20 个账号

## 更多Instagram内容

- [Instagram API](https://okdata.online/zh/apis/instagram/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](https://okdata.online/zh/answers/instagram-api-cost-per-1000/)
- [Instagram Graph API 有哪些限制？能读别人账号的帖子和评论吗？](https://okdata.online/zh/answers/instagram-graph-api-limits/)
- [怎么找到某个细分领域的 Instagram 博主，并按粉丝数排序？](https://okdata.online/zh/answers/find-instagram-creators-by-niche/)
- [不是自己管理的 Instagram 账号，怎么用 API 拿到帖子下的评论？](https://okdata.online/zh/answers/instagram-comments-api-other-accounts/)
- [怎么用 API 拿到某个 Instagram 话题标签下的帖子？](https://okdata.online/zh/answers/instagram-hashtag-posts-api/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [评论回复接口](https://okdata.online/zh/roles/comments-replies-list/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)

## 资料来源

- [Meta: Comment Moderation (comments on media your app's users own)](https://developers.facebook.com/docs/instagram-platform/comment-moderation/) (读取于 2026-11-18)
- [Meta: Business Discovery (other professional accounts' basic data and media)](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (读取于 2026-11-18)
- [Meta: Hashtag Search (top and recent media for a hashtag, with limits)](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (读取于 2026-11-18)
- [Meta: Instagram Platform overview (APIs for professional accounts)](https://developers.facebook.com/docs/instagram-platform/overview/) (读取于 2026-11-18)

这个问题出现过的地方（读取于 2026-11-18）：

- https://github.com/dmthepm/mainbranch/issues/8
- https://github.com/jlbadano/ig-mcp/issues/30
- https://github.com/CLABS-ORGANIZATION/clabs-instagram-mcp/issues/2
- https://stackoverflow.com/questions/73741109
- https://stackoverflow.com/questions/76578220

更新于 2026-12-11
