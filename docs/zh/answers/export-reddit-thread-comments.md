网页版：https://okdata.online/zh/answers/export-reddit-thread-comments/

# 怎么把一个 Reddit 帖子下的评论全部导出来做分析？

> 把一个 Reddit 帖子的评论导成带正文、作者、得分、时间和上级评论 ID 的表格，用一个游标翻页，不用一个个展开“更多评论”。每个帖子的费用、Python 导出 CSV 和局限。

**简短回答：**把帖子链接传给 okdata 的 Reddit 帖子评论接口，按 `cursor` 一直翻到 `has_more` 为 false。每页约 10 条评论，连同下面的前几层回复，收 $0.0025，每 1,000 条评论按 $0.25 估算。每一行都有正文、作者、得分、时间和 `parent_id`，足够还原整棵回复树。

一位用户研究员手上有五个 r/BuyItForLife 里讨论吸尘器的帖子，每个 300 到 1,500 条评论，想把每条评论变成表格里的一行，再按主题打标签。Reddit 官方 API 返回的是一棵带“加载更多评论”占位的树，每个占位都要再发一次请求。所以用它展开一个大帖子很慢，翻社区帖子时好用的 `after` 参数，到了评论这里也不起作用。何况从 2026 年 10 月 31 日起，Reddit 已经不再受理这个 API 的新申请。

[Reddit 帖子评论](/zh/apis/reddit/posts/comments/list/)把整个帖子的评论拍平成一行一行返回，用一个游标逐页翻。

## 步骤

1. **先看规模。** [Reddit 帖子详情](/zh/apis/reddit/posts/get/)（$0.0025）返回标题、正文、得分、赞同比例和评论数。
2. **选排序。** `sort=best` 是 Reddit 的默认排序，`popular` 把得分最高的评论排前面，`latest` 按最新排。
3. **逐页翻。** 传 `url`，或者帖子 ID（带不带 `t3_` 都行），按 `page.next_cursor` 往下翻。
4. **还原回复树。** `parent_id` 为空的是一级评论，其他每一行都写明了它回复的是哪条评论。

## 用 Python 导出 CSV

```python
import csv, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
THREAD = "https://www.reddit.com/r/nasa/comments/1nnrvkr/"  # 换成任意帖子链接

rows, cursor = [], None
for _ in range(300):  # 超大帖子的硬上限
    params = {"url": THREAD, "sort": "best", **({"cursor": cursor} if cursor else {})}
    body = requests.get(API + "/v1/reddit/list/post_comments", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    rows += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

with open("thread.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "parent_id", "author", "score", "replies", "published_at", "text"])
    for c in rows:
        w.writerow([c["id"], c["parent_id"] or "", c["author"]["username"], c["likes"], c["replies"],
                    c["published_at"], c["text"]])
print(len(rows), "条评论")
```

用 `pandas.read_csv("thread.csv")` 读进来就是一个 dataframe，可以打标签、做统计，也可以分批交给模型。

## 费用

| 帖子 | 页数（约） | 费用 |
|---|---|---|
| 200 条评论 | 20 | $0.05 |
| 1,000 条评论 | 100 | $0.25 |
| 五个帖子，共 4,000 条评论 | 400 | $1.00 |

回复和它所回复的评论在同一页返回，所以回复多的帖子，实际页数通常比表里少。

## 局限

- 回复只返回前几层。来回争论很多轮的长楼会被截断，可以拿导出的行数和帖子详情里的评论数对一下。
- 帖子上的评论数也包含已被删除或移除的评论，所以即使楼层不深，导出的行数通常也会少一些。
- `likes` 里是评论的得分，也就是 Reddit 的赞成票减反对票，不是点赞数。
- 用户名属于个人信息。做研究时，分享文件前先把用户名换成固定的化名；之后在 Reddit 上被删掉的评论也要删掉，Reddit 对自己的 API 用户就是这么要求的。
- 如果是视频帖子，[Reddit 视频字幕](/zh/apis/reddit/posts/transcript/get/)（$0.005）能补上视频里说的话；没有字幕的视频也照常计费。

## 其他办法

如果你已经有 Data API 权限，官方 API 在 Reddit 2027 年 3 月关闭公共访问之前都还能用。高校研究者可以向 Reddit 咨询 r/reddit4researchers 研究数据计划。只有一个帖子的话，把所有“加载更多评论”都点开，再手动保存网页也行。各平台评论分析的做法见[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论
- [Reddit 帖子详情](https://okdata.online/zh/apis/reddit/posts/get/) `reddit.posts.get`：$0.0025/次
- [Reddit 视频字幕](https://okdata.online/zh/apis/reddit/posts/transcript/get/) `reddit.posts.transcript.get`：$0.005/次

## 更多Reddit内容

- [Reddit API](https://okdata.online/zh/apis/reddit/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [怎么让 AI 智能体读 Reddit 的帖子和评论？](https://okdata.online/zh/answers/reddit-posts-comments-ai-agent/)
- [Reddit 不再批新的 API 应用了，还有能给 Claude 或 Cursor 用的 Reddit MCP 服务吗？](https://okdata.online/zh/answers/reddit-mcp-server-claude/)
- [怎么监控 Reddit 上新出现的、提到自家品牌的帖子？](https://okdata.online/zh/answers/monitor-brand-mentions-reddit/)
- [2026 年 Reddit API 怎么收费？小项目还能申请到吗？](https://okdata.online/zh/answers/reddit-api-pricing-2026/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [字幕接口](https://okdata.online/zh/roles/transcripts-get/)
- [Reddit 趋势搜索：今日榜单](https://okdata.online/zh/tools/hot-search/reddit/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/36366388
- https://stackoverflow.com/questions/66178703

更新于 2026-11-15
