网页版：https://okdata.online/zh/answers/social-media-comments-cost-per-1000/

# 采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？

> 采集抖音、小红书、B站和 TikTok、YouTube、Instagram、X、Reddit 各 1,000 条评论要多少钱：官方接口的价格或限制，按次单价和实测每页条数，附一段刚好停在 1,000 条的脚本。

**简短回答：**在 okdata 上，1000 条 TikTok 评论 $0.05，抖音 $0.125，B站 $0.125，YouTube $0.125，小红书 $4.50。计费按页走，不按条，所以每页条数和单价一样重要：TikTok 一页约 50 条、$0.0025，小红书一页约 10 条、$0.045。

想看清用户怎么评价一款新品，1000 条评论差不多是个起步量：反复出现的槽点、没人回答的问题、买家自己的说法，到这个量级基本都能看出来。用 okdata 采这 1000 条，TikTok 是 $0.05，小红书是 $4.50，其他平台各有不同。

## 每 1000 条评论的价格

评论接口都按次计费，一次调用返回一页。各平台一页能放的评论数不一样，所以只看单次价格会看偏，要折算到每 1,000 条再比。下表的条数是 2026-12-18 对每个接口各调一次的实测，选的都是有几百到上万条评论的内容。

| 平台和接口 | 官方接口 | okdata 每次调用 | 每次返回条数（实测） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 抖音：[视频评论](/zh/apis/douyin/videos/comments/list/) | 只能拿授权给你的账号的数据，且不允许做数据服务 | $0.0025 | 20 | $0.125 |
| 小红书：[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) | 没有对外的评论接口 | $0.045 | 10 | $4.50 |
| B站：[视频评论](/zh/apis/bilibili/videos/comments/list/) | 本页未核对 | $0.0025 | 20 | $0.125 |
| TikTok：[视频评论](/zh/apis/tiktok/videos/comments/list/) | 只有 Research API，仅限获批的非营利研究者（每次最多 100 条，每天 1,000 次），不对商业用途开放 | $0.0025 | 50 | $0.05 |
| YouTube：[视频评论](/zh/apis/youtube/videos/comments/list/) | 配额内免费：每次调用扣 1 个单位，最多 100 条评论串，每天 10,000 单位 | $0.0025 | 20 | $0.125 |
| Instagram：[帖子评论](/zh/apis/instagram/posts/comments/list/) | 只能读你自己的专业账号发的帖子下的评论 | $0.005 | 8 和 11（两条帖子） | 约 $0.53 |
| X：[帖子回复](/zh/apis/x/posts/replies/list/) | $5.00（回复也按帖子读取计费，每条 $0.005） | $0.0035 | 36 | 约 $0.07 |
| Reddit：[帖子评论](/zh/apis/reddit/posts/comments/list/) | 没有公开价格，商业用途要和 Reddit 另签协议 | $0.0025 | 8（含楼中楼） | 约 $0.31 |

Instagram 和 Reddit 这次都没回满一页（满页分别是 15 条和 10 条），所以每 1,000 条按实际拿到的条数算。各平台还有单独一页，官方限制写得更细：[抖音](/zh/answers/douyin-api-cost-per-1000/)、[小红书](/zh/answers/xiaohongshu-note-search-api-price/)、[TikTok](/zh/answers/tiktok-api-cost-per-1000/)、[YouTube](/zh/answers/youtube-api-cost-per-1000/)、[Instagram](/zh/answers/instagram-api-cost-per-1000/)、[X](/zh/compare/x-twitter-data-apis/)、[Reddit](/zh/answers/reddit-api-pricing-2026/)。

## 其他几类服务怎么计费

| 服务类型 | 怎么计费 | 1,000 条评论怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次请求返回一页评论 | 单次价格 ÷ 每页条数 × 1,000 | 各平台一页实际回来多少条，楼中楼是否算在同一页里 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用、积分或条数 | 月费 ÷ 额度能换到的评论数 × 1,000 | 用不满额度时，实际单价会更高 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 每次运行有没有最低消费；回复算不算结果 |

举个实际的抖音任务：搜一次关键词，挑 20 条视频，每条拉 250 条评论，总共 5000 条，费用是 $0.647。

## 够数就停

```python
import os, requests
from decimal import Decimal

URL = "https://api.okdata.online/v1/douyin/list/video_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def collect(video_id, target=1000):
    comments, cursor, spent = [], None, Decimal("0")
    while len(comments) < target:
        params = {"id": video_id, "sort": "hot", **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        comments += body["data"]["items"]
        spent += Decimal(body["meta"]["billing"]["amount"])
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return comments[:target], spent
```

## 影响账单的几件事

- 一条视频只有 120 条评论的话，翻几页就到底了，实际花费比表里少。
- 多数接口返回一级评论并带回复数；Reddit 的楼中楼会直接排在同一个列表里。
- 只返回公开评论。视频被删返回 `not_found`。

## 其他办法

如果只要 YouTube，[YouTube 官方 Data API](https://developers.google.com/youtube/data/getting-started) 在默认每日配额内免费，拉评论属于很便宜的读操作，手上有 Google Cloud 项目就先用它（[每个接口扣多少配额](/zh/answers/youtube-data-api-quota-cost/)）。MediaCrawler 这类开源爬虫也能采抖音、B站、小红书评论，用你自己登录的账号，不花调用费，代价是自己的时间和账号风险。拿到评论之后怎么分析，可以看[口碑研究](/zh/solutions/word-of-mouth/)；全部价格在[价格页](/zh/pricing/)。

## 用到的接口

- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`：$0.005/次 · 每页约 15 条评论
- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) `x.posts.replies.list`：$0.0035/次 · 每页约 35 条帖子
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`：$0.0025/次 · 每页约 10 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用](https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/)
- [智能体读抓来的评论和帖子，怎么防提示词注入？](https://okdata.online/zh/answers/prompt-injection-scraped-social-text/)

## 资料来源

- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)
- [okdata 文档：分页](https://okdata.online/zh/docs/pagination/) (读取于 2026-11-12)
- [抖音开放平台：能力使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-12-18)
- [TikTok for Developers：Research API 常见问题](https://developers.tiktok.com/doc/research-api-faq/) (读取于 2026-12-18)
- [YouTube Data API：commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (读取于 2026-12-18)
- [Meta for Developers：Instagram Platform 概览](https://developers.facebook.com/docs/instagram-platform/overview/) (读取于 2026-12-18)
- [X API：按量付费价格](https://docs.x.com/x-api/getting-started/pricing) (读取于 2026-12-18)

更新于 2026-12-18
