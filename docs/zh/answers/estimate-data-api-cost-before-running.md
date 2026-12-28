网页版：https://okdata.online/zh/answers/estimate-data-api-cost-before-running/

# 跑一个社媒数据任务之前，怎么提前知道要花多少钱？

> 抖音、YouTube 数据任务开跑前先估价：把任务拆成调用次数，用公开价格表算出总价，在代码里设硬上限，再用每次返回的扣费核对。

**简短回答：**先数调用次数，再乘以各接口公开的单价。一个抖音调研任务，30 次搜索加 150 页评论，在 okdata 上是 $1.035：搜索每次 $0.022，评论每页 $0.0025。按次计费的价格和返回条数无关，所以这个估算也就是这次任务最多会花的钱。

市场负责人批一次数据采集之前，总得有人先报个价。按次计费的接口，报价就是算术题，三步做完。

## 第一步：把任务写成调用次数

一个典型的抖音品类调研：10 个关键词，每个搜 3 页，再从里面挑 30 条视频看评论，每条拉 5 页。

| 步骤 | 接口 | 次数 | 费用 |
|---|---|---|---|
| 搜索 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | 10 × 3 = 30 | $0.66 |
| 评论 | [抖音视频评论](/zh/apis/douyin/videos/comments/list/) | 30 × 5 = 150 | $0.375 |
| 合计 | | 180 | $1.035 |

同样的结构放到 YouTube，搜索这一步用 [YouTube 视频搜索](/zh/apis/youtube/videos/search/)，是 $0.15。

## 第二步：按价格表算，再在代码里封顶

所有价格都在[价格页](/zh/pricing/)，页面上还有按月估算的费用计算器；机器可读的版本在 `https://okdata.online/prices.json`。通过 [MCP](/zh/mcp/) 接入的智能体可以先调用免费的 `describe` 工具查单价，再决定要不要花钱。

```python
import os, requests
from decimal import Decimal

book = requests.get("https://okdata.online/prices.json", timeout=30).json()
price = {e["id"]: Decimal(e["price"]) for e in book["endpoints"]}
plan = {"douyin.videos.search": 30, "douyin.videos.comments.list": 150}
estimate = sum(price[k] * n for k, n in plan.items())
print("预估:", estimate, "USD")

BUDGET, spent = estimate, Decimal("0")
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(endpoint_path, **params):
    global spent
    if spent >= BUDGET:
        raise RuntimeError(f"已到预算上限: {spent} USD")
    body = requests.get(f"https://api.okdata.online{endpoint_path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    spent += Decimal(body["meta"]["billing"]["amount"])
    return body

first_page = call("/v1/douyin/search/videos", query="露营装备")
```

## 第三步：边跑边核对

每次返回都带 `meta.billing.amount` 和 `balance_after`。随时可以用 `GET https://api.okdata.online/v1/account` 看余额，用 `GET https://api.okdata.online/v1/calls/{request_id}` 查任何一次调用花了多少。

## 为什么估算靠得住

- 按次计费的接口，一页 20 条和一页 3 条价格一样，结果少了不会更贵。
- 每次调用前，先从余额里冻结这次最多可能花的钱。余额不够就直接拒绝，返回 `insufficient_balance`，不扣费。
- 唯一按条计费的[公众号搜索](/zh/apis/wechat_mp/accounts/search/)，每次最多 $0.64。

估算的偏差多半来自计划本身：某个关键词内容比预想的少，提前翻到底，花得更少；让智能体一直找到满意为止，就可能跑很久。给智能体同时设预算和翻页上限。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [用平台官方 API 还是第三方社媒数据接口？](https://okdata.online/zh/answers/official-api-vs-third-party-social-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)

## 资料来源

- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)

更新于 2026-11-12
