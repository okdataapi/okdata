网页版：https://okdata.online/zh/answers/social-media-data-budget-for-thesis/

# 写论文需要社媒数据，学生大概要准备多少预算？

> 用微博帖子、B站/抖音/TikTok 评论写论文，数据预算怎么算：几种常见研究设计的费用、先小样本试采、采集脚本，以及方法部分该写什么。

**简短回答：**比多数同学想的少。一份常见的论文语料，5000 条微博加 2 万条 B站评论，在 okdata 上是 $3.75：微博搜索每次 $0.0025、约 10 条，B站评论每次 $0.0025、约 20 条。先用新 key 自带的试用额度做小样本，再按正式采集加一次补采来做预算。

研究网络舆论的论文，一般需要几千条帖子，再加 1 万到 5 万条评论。按页计费的话，这在课题经费里是很小的一笔，往往比旁边的问卷或转录费用还低。

## 三四种常见设计

| 研究设计 | 接口 | 调用次数 | 费用 |
|---|---|---|---|
| 某话题 5000 条微博 | [微博搜索](/zh/apis/weibo/posts/search/) | 500 | $1.25 |
| 100 条 B站视频下的 2 万条评论 | [B站视频评论](/zh/apis/bilibili/videos/comments/list/) | 1000 | $2.50 |
| 1 万条抖音评论 | [抖音视频评论](/zh/apis/douyin/videos/comments/list/) | 500 | $1.25 |
| 跨平台对比章节再加 1 万条 TikTok 评论 | [TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/) | 200 | $0.50 |

预算建议分三段：小样本试采、正式采集、再留一次补采，以防导师让你加关键词或者延长时间段。每个新 key 自带 $0.20 试用额度，够在便宜的接口上跑一个小样本，先确认数据能不能回答你的研究问题。

## 自带记录的采集脚本

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def collect(query, pages, path):
    cursor = None
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "published_at", "text", "likes", "reposts", "comments", "fetched_at"])
        for _ in range(pages):
            params = {"query": query, "sort": "latest", **({"cursor": cursor} if cursor else {})}
            body = requests.get(URL, headers=H, params=params, timeout=60).json()
            if body["code"] != "ok":
                raise RuntimeError(f"{body['code']}: {body['message']}")
            for p in body["data"]["items"]:
                m = p["metrics"]
                w.writerow([p["id"], p["published_at"], p["text"], m["likes"], m["reposts"], m["comments"], body["meta"]["fetched_at"]])
            if not body["page"]["has_more"]:
                break
            cursor = body["page"]["next_cursor"]
```

## 方法部分要写清楚的

- 记下具体的检索词、排序方式、采集日期，以及每一页的 `fetched_at` 时间。平台搜索结果会变，采集时间本身就是数据的一部分。
- 说明只纳入了采集时公开可见的内容，已删除或设为私密的内容不在样本里。
- 分析前删除或哈希处理用户名，原始文件妥善保存；学校要求伦理审查的，提前申请。公开帖子里同样有个人信息。

## 更便宜或更正式的路

如果你所在的学校符合条件，TikTok 的 [Research API](https://developers.tiktok.com/products/research-api) 申请并通过项目审核后免费，只做 TikTok 的论文用它更有说服力。现成的公开数据集不花钱，值得先找一找。开源爬虫也免费，前提是你有时间一直维护它。从评论里归纳主题的做法，可以参考[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用](https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/)
- [爬抖音、TikTok 一定要买代理 IP 吗？要花多少钱？](https://okdata.online/zh/answers/do-i-need-proxies-for-social-media-scraping/)
- [批量任务里重试数据接口，怎么保证不被重复扣费？](https://okdata.online/zh/answers/retry-api-calls-without-double-billing/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ellencarlsson/BookTok/issues/4

更新于 2026-11-12
