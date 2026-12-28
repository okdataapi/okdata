网页版：https://okdata.online/zh/answers/bluesky-post-replies-export/

# 怎么把一条 Bluesky 帖子下的回复全部导出来？

> 一次调用拿到 Bluesky 帖子下的直接回复：正文、作者、点赞、回复数和时间，JSON 格式，直接进表格、情感分析脚本或 AI 智能体。附一条 198 回复帖子的实跑结果。

**简短回答：**把帖子链接传给 okdata 的 Bluesky 帖子回复接口（/v1/bluesky/posts/comments/list）。一次调用 $0.0025，按 Bluesky 自己的顺序返回帖子的直接回复，最多约 200 条，每条带正文、作者账号、点赞数、回复数和时间。想看楼中楼，把某条回复的 id 再传给同一个接口即可。不需要 Bluesky 账号，也不用应用密码。

在 Bluesky 应用里，回复是一条要往下翻的讨论串，看看可以，但想回答「大家到底在要什么」「哪条吐槽最多人赞同」就不方便了。这时需要的是一行一行的数据：谁说的、说了什么、多少赞、什么时候。

[Bluesky 帖子回复](/zh/apis/bluesky/posts/comments/list/)一次请求就能拿到。传入帖子链接（`https://bsky.app/profile/<账号>/post/<id>`），返回直接回复的 JSON，最多约 200 条，不用翻页。每条回复都有 `id`，传回同一个接口就能拿到它下面的回复。

```bash
curl -G "https://api.okdata.online/v1/bluesky/posts/comments/list" \
  --data-urlencode "url=https://bsky.app/profile/bsky.app/post/3n22yg6lg2k2f" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

## 实跑结果

2026 年 12 月 7 日，我们拉了 Bluesky 官方账号宣布新通知页面的那条帖子（11 月 11 日发布，3,598 赞，应用显示 198 条回复）。调用一次，花 $0.0025，拿到 126 条直接回复。应用里的 198 还算上了楼中楼，那部分要拿回复的 id 再查。

| 看了什么 | 结果 |
|---|---|
| 返回的直接回复 | 126 条 |
| 这些回复的点赞合计 | 614 |
| 每条回复点赞中位数 | 2 |
| 零赞回复 | 36 条 |
| 下面还有人接着回的 | 32 条 |
| 发在头两天（11 月 11–12 日） | 126 条里占 111 条 |

公告本身语气轻松，回复区可不是：点赞最多的五条（140、30、26、25、24 赞）全在问能不能切回旧版，或者把原来的「提及」标签页还回来。排第一的那条，赞数比后面四条加起来还多。这种信号，只有把回复按点赞排一下才看得出来，顺着读是读不出来的。

## 常见用法

- **收产品反馈**：把自己发布帖下的回复按点赞排序，最多人认同的需求一眼就能看到。
- **情感和话题标注**：`text` 列交给模型，点赞数天然就是每条意见的权重。
- **盯竞品**：拉别家公告下的回复，看他们的用户在抱怨什么。
- **AI 智能体**：用户贴一个链接，智能体调接口、总结讨论，全程不用登录 Bluesky。

## 需要知道的限制

- 一次调用覆盖直接回复，最多约 200 条，特别大的讨论串到此为止；楼中楼每条回复要单独调一次。
- 不含回复者的粉丝数。Bluesky 本身没有 IP 属地。
- 只能读公开帖子。

拿你关心的帖子试一下：[在控制台拿一个 key](/zh/console/)，新账号一般有 $0.20 试用额度，够拉很多个上面这样的讨论串。

## 用到的接口

- [Bluesky 帖子回复](https://okdata.online/zh/apis/bluesky/posts/comments/list/) `bluesky.posts.comments.list`：$0.0025/次 · 每页约 200 条评论

## 更多Bluesky内容

- [Bluesky API](https://okdata.online/zh/apis/bluesky/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-07）：

- https://docs.bsky.app/docs/api/app-bsky-feed-get-post-thread

更新于 2026-12-07
