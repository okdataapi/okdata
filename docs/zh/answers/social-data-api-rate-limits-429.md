网页版：https://okdata.online/zh/answers/social-data-api-rate-limits-429/

# 社媒数据接口有什么频率限制？遇到 429 怎么处理？

> B站、微博采集任务里社媒数据接口的频率限制怎么运作：每个 key 的突发量和恢复速度，告诉你当前余量的响应头，以及一个让 429 很少出现的节流写法。

**简短回答：**在 okdata 上，每个 key 可以先连发一小批，之后按每秒固定的数量恢复；账户信息和每次返回的响应头都会告诉你还剩多少。超了会返回 429，从不扣费，并告诉你要等几秒，等一下重发就行。大任务按恢复速度来排：1 万页 B站评论不管一小时跑完还是一天跑完，都是 $25.00。

自己爬平台时，429 是针对你账号的警告：用过 twscrape 的人都见过 [Ban detected: 429, (88) Rate limit exceeded](https://github.com/vladkens/twscrape/issues/274) 这句。数据接口返回的 429 只说明一件事：你发得比 key 允许的快。不会封号，不会扣费，返回里还告诉你什么时候可以再试。

## 限制怎么运作

每个 key 有一个令牌桶：一次能连发的调用数（突发量），以及每秒稳定恢复的数量。

```bash
curl -s "https://api.okdata.online/v1/account" -H "Authorization: Bearer $OKDATA_API_KEY" | jq '.data.rate_limit'
# {"tier": "...", "burst": ..., "per_second": ...}
```

带 key 的每次返回还有这些响应头：

| 响应头 | 含义 |
|---|---|
| `X-RateLimit-Limit` | 突发上限 |
| `X-RateLimit-Remaining` | 桶里现在还剩几次 |
| `X-RateLimit-Reset` | 再过几秒桶会重新装满 |
| `Retry-After` | 仅 429 时出现：要等几秒 |

429 的返回体就是标准错误格式：`code: "rate_limited"`，`charged: false`，`retry: "yes"`，以及 `retry_after_seconds`。

## 先控节奏，别硬扛 429

```python
import os, time, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
limit = requests.get("https://api.okdata.online/v1/account", headers=H, timeout=30).json()["data"]["rate_limit"]
gap = 1 / limit["per_second"]                     # 桶能长期维持的节奏

def get(path, **params):
    while True:
        r = requests.get(f"https://api.okdata.online{path}", headers=H, params=params, timeout=60)
        body = r.json()
        if body["code"] != "rate_limited":
            time.sleep(gap)
            return body
        time.sleep(body["retry_after_seconds"])     # 不扣费，等一下重发

for bv in ["BV1xx411c7mD"]:
    page = get("/v1/bilibili/list/video_comments", id=bv, sort="hot")
```

并发的 worker 数不要超过突发上限；如果 `X-RateLimit-Remaining` 总是掉到 0，就再放慢一点。

## 大任务按时间排，不只按钱排

恢复速度是每秒 r 次的话，N 次调用大约要 N ÷ r 秒。费用和快慢无关：[B站视频评论](/zh/apis/bilibili/videos/comments/list/)每页 $0.0025，[B站视频搜索](/zh/apis/bilibili/videos/search/)每次 $0.0025，[微博搜索](/zh/apis/weibo/posts/search/)每次 $0.0025，一口气发完还是分散到一整晚，价格都一样。如果截止时间需要的吞吐量超过你的 key 允许的范围，可以发邮件给 hello@okdata.online 问更高的档位。

## 容易踩的坑

- 限制按 key 计算。两个脚本共用一个 key，就是共用一个桶。
- 第一次请求还在执行时，用同一个 `Idempotency-Key` 重试，也会返回 `rate_limited`，等待 1 秒。
- 平台本身也有限制。平台满载时返回 `busy`，同样不扣费，退避的时间要更长一些。

每个返回码和对应的重试建议，见[错误码](/zh/docs/errors/)。

## 用到的接口

- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [怎么抓取 B 站视频下面的评论？](https://okdata.online/zh/answers/bilibili-video-comments-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/vladkens/twscrape/issues/274
- https://github.com/jackwener/OpenCLI/issues/2456

更新于 2026-11-12
