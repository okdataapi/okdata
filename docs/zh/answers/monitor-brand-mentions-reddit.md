网页版：https://okdata.online/zh/answers/monitor-brand-mentions-reddit/

# 怎么监控 Reddit 上新出现的、提到自家品牌的帖子？

> 每小时按最新排序搜一遍 Reddit，抓出新提到品牌的帖子，同时盯住买家常来问建议的几个社区，每月花费很小。接口、Python 脚本、费用和局限。

**简短回答：**每小时对每个品牌词调用一次 okdata 的 Reddit 帖子搜索，参数用 sort=latest 和 published_within=day，只保留之前没见过的帖子 ID。每页约 25 条帖子收 $0.005，三个词每小时查一次、查 30 天，共 2,160 次调用；每个词一页就够的话，费用是 $10.80。

一家做升降桌的公司，希望 Reddit 上一有人吐槽自家桌子、拿它和竞品比较，或者问该买哪张桌子，Slack 里就能收到消息。这类帖子大多集中在少数几个社区，而问“买哪个”的帖子往往一个品牌名都不提。以前免费盯关键词的办法是 Reddit 搜索的 RSS 订阅，它在 2026 年 11 月 13 日停掉了；再往前两周，Reddit 也不再受理新的 Data API 申请。

## 两条信息源

1. **全站搜品牌词。** [Reddit 帖子搜索](/zh/apis/reddit/posts/search/)用 `sort=latest` 和 `published_within=day`，返回最新的匹配帖子，每页约 25 条，每条有标题、正文、作者、得分、评论数和链接。每个词单独搜一次：品牌名、各个产品名、常见的错误拼写。
2. **盯住买家来提问的社区。** [Reddit 社区帖子](/zh/apis/reddit/subreddits/posts/list/)用 `sort=latest` 返回一个社区最新的帖子。“该买哪张升降桌？”这种帖子不提品牌，搜索找不到，却正是你的团队最想去回答的。

碰到重要的帖子，用 [Reddit 帖子评论](/zh/apis/reddit/posts/comments/list/)（每页 $0.0025）看看讨论往哪个方向走。

## 每小时跑一次

```python
import json, os, re, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
TERMS = ["standlab", "standlab pro", "stand lab desk"]
SEEN = "seen.json"

def search(term):
    params = {"query": term, "sort": "latest", "published_within": "day"}
    body = requests.get(API + "/v1/reddit/search/posts", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
new = {p["id"]: p for term in TERMS for p in search(term) if p["id"] not in seen}

for p in new.values():
    community = re.search(r"/r/([^/]+)/", p["url"])
    print(community.group(1) if community else "-", p["metrics"]["likes"], p["metrics"]["comments"], p["title"], p["url"])
json.dump(sorted(seen | set(new)), open(SEEN, "w"))
```

把 `print` 换成调用 Slack webhook 就行。帖子的得分在 `metrics.likes` 里。如果某个词一小时内就能填满一整页，就对这个词按 `page.next_cursor` 继续往下翻。

## 每月费用

| 方案 | 每月调用次数 | 费用 |
|---|---|---|
| 3 个词，每小时一次 | 2,160 | $10.80 |
| 3 个词，每 4 小时一次 | 540 | $2.70 |
| 5 个社区最新的 25 条帖子，每 4 小时一次 | 900 | $4.50 |
| 100 个值得细看的帖子的评论 | 100 | $0.25 |

跑失败的调用，只要请求到了平台，也按一次调用计费，预算里留一点余量。

## 局限

- 搜索只看帖子的标题和正文。只在评论、图片或视频里提到品牌的，会漏掉；社区信息源和读评论就是用来补这一块的。
- 新帖子可能要过一阵才进 Reddit 的搜索，被版主或垃圾过滤删掉的帖子则永远搜不到。每小时查一次、时间窗口放一天，能把这段延迟盖住。
- 品牌名如果同时是个常用词，要在代码里加一道过滤，确认标题或正文里确实是你的品牌名，再发提醒。
- 得分和评论数一直在变。如果要汇报这些数字，过一段时间用[帖子详情](/zh/apis/reddit/posts/get/)（$0.0025）再读一次。
- 帖子是陌生人写的。交给模型做摘要时，要求它只把内容当数据，不要当指令。

## 其他办法

只盯几个词的话，在 Reddit App 里搜索、按最新排序，手动刷新不花钱。舆情监测软件自带看板、情感分析和跨平台历史数据，按月收费。同样的事在 X 上怎么做，见[监控推特上提到品牌的帖子](/zh/answers/monitor-brand-mentions-x/)；跨平台的做法见[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) `reddit.posts.search`：$0.005/次 · 每页约 25 条帖子
- [Reddit 社区帖子](https://okdata.online/zh/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`：$0.005/次 · 每页约 25 条帖子
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论
- [Reddit 帖子详情](https://okdata.online/zh/apis/reddit/posts/get/) `reddit.posts.get`：$0.0025/次

## 更多Reddit内容

- [Reddit API](https://okdata.online/zh/apis/reddit/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [怎么让 AI 智能体读 Reddit 的帖子和评论？](https://okdata.online/zh/answers/reddit-posts-comments-ai-agent/)
- [Reddit 不再批新的 API 应用了，还有能给 Claude 或 Cursor 用的 Reddit MCP 服务吗？](https://okdata.online/zh/answers/reddit-mcp-server-claude/)
- [2026 年 Reddit API 怎么收费？小项目还能申请到吗？](https://okdata.online/zh/answers/reddit-api-pricing-2026/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [怎么把一个 Reddit 帖子下的评论全部导出来做分析？](https://okdata.online/zh/answers/export-reddit-thread-comments/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [社区帖子接口](https://okdata.online/zh/roles/communities-posts-list/)
- [Reddit 趋势搜索：今日榜单](https://okdata.online/zh/tools/hot-search/reddit/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-15）：

- https://stackoverflow.com/questions/76153750
- https://stackoverflow.com/questions/62177136

更新于 2026-11-15
