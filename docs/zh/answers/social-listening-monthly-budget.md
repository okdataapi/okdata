网页版：https://okdata.online/zh/answers/social-listening-monthly-budget/

# 做一个社媒舆情监测，每个月大概要花多少钱？

> 微博、小红书、抖音、X 关键词监测的月度预算怎么算：每天多少次调用、一个月多少钱，以及哪几个设置对总数影响最大。

**简短回答：**在 okdata 上做一个常见的品牌监测：10 个关键词，每天早晚各查一次，微博、小红书、抖音、X 每次各查一页，一个月 2400 次调用，费用 $45.30。再加上每小时存一次微博热搜，多 $1.80。没有月费，账单就是调用次数乘以各接口单价。

设想一个消费品牌，每天中午前想知道昨晚到今早大家在说什么：品牌名、两条产品线，再加七个竞品词，一共 10 个关键词，早晚各查一次，覆盖四个平台。下面算一个月要花多少，以及哪些设置最影响总价。

## 基础方案

10 个关键词 × 每天 2 次 × 30 天 = 每个平台 600 次调用，每次查一页。

| 平台 | 接口 | 每次 | 每月次数 | 月费用 |
|---|---|---|---|---|
| 微博 | [微博搜索](/zh/apis/weibo/posts/search/) | $0.0025 | 600 | $1.50 |
| 小红书 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | $0.045 | 600 | $27.00 |
| 抖音 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | $0.022 | 600 | $13.20 |
| X | [X 帖子搜索](/zh/apis/x/posts/search/) | $0.006 | 600 | $3.60 |
| 微博热搜，每小时一次 | [微博热搜](/zh/apis/weibo/trends/list/) | $0.0025 | 720 | $1.80 |

想先小规模试，5 个关键词、每天一次、只看微博和小红书，一个月 $7.125。

## 按影响大小排的几个旋钮

1. **平台。** 各平台单价不同，加一个或减一个平台，对总价的影响最大。
2. **频率。** 从每天两次改成每小时一次，调用量翻 12 倍。大多数品牌只在新品上市或出事的那几天才需要按小时查。
3. **每次翻几页。** 冷门词一页就够；热门词两次检查之间冒出来的内容可能超过一页，不往后翻就会漏。
4. **关键词数量。** 线性增长，20 个词就是 10 个词的两倍。

## 翻到上次看过的就停

```python
import os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def new_posts(keyword, seen_ids, max_pages=3):
    fresh, cursor = [], None
    for _ in range(max_pages):
        params = {"query": keyword, "sort": "latest", **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        items = body["data"]["items"]
        fresh += [p for p in items if p["id"] not in seen_ids]
        if any(p["id"] in seen_ids for p in items) or not body["page"]["has_more"]:
            break                            # 已经接上上一次的内容，不再付费翻页
        cursor = body["page"]["next_cursor"]
    return fresh
```

## 和其他方案比

订阅制的舆情系统自带看板、预警和情感分析，团队里没人写脚本的话，买它更省心。用开源爬虫自建几乎没有调用费，但看看这个[用 twscrape 监测 1400 个 X 账号](https://github.com/vladkens/twscrape/issues/268)的讨论就知道，账号轮换和频率限制要花多少精力。拿到内容后怎么整理成每周简报，可以看[口碑研究](/zh/solutions/word-of-mouth/)；最新价格在[价格页](/zh/pricing/)。

## 用到的接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [能不能给 ChatGPT 接上抖音、小红书的数据？](https://okdata.online/zh/answers/chatgpt-douyin-xiaohongshu-data/)
- [怎么给 LangChain / LangGraph 智能体加上社媒数据工具？](https://okdata.online/zh/answers/langchain-mcp-social-data-tools/)
- [MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用](https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/vladkens/twscrape/issues/268
- https://www.v2ex.com/t/670942

更新于 2026-11-12
