网页版：https://okdata.online/zh/answers/social-data-api-reliability-failover/

# 平台改版或者接口出故障，社媒数据接口会怎样？

> 抖音、X、YouTube 改版或接口出故障时，一个社媒数据接口应该怎么表现：自动重试、失败怎么计费、状态可查、字段不变，以及该问服务商的几个问题。

**简短回答：**靠谱的接口会把故障挡在你的代码之外：先在内部自动重试；重试后仍失败时返回一个写明是否扣费、能否重试的错误；字段保持不变。在 okdata 上，请求到了平台的调用，失败也按接口价格计一次费，我们这边内部重试多少次都只算这一次，比如 X 搜索每次 $0.006；之后你自己重试，是一次新的调用，照常计费。

平台一直在变。抖音换请求签名，接口[说下线就下线](https://github.com/jackwener/OpenCLI/issues/2197)，开源工具一停就要等人来修。付费的数据接口并不能让这些事消失，你买的是有人替你处理。所以问任何一家服务商，关键是：他们处理的这段时间，你这边看到的是什么。

## 出故障时 okdata 怎么做

- **自动重试。** 遇到平台出错、繁忙或超时，我们这边会先自动重试，你这边感觉不到。
- **失败只计一次费。** 重试后仍失败时，返回 `fetch_failed`（502）或 `busy`（503），`retry: "yes"`。请求到了平台的话，这次按接口价格计一次费，返回体里 `charged` 为 true，并给出 `amount`；我们这边重试多少次都只算一次。一次失败的[抖音搜索](/zh/apis/douyin/videos/search/)收 $0.022，你再重试是新的调用，照常 $0.022。
- **字段不变。** 每个平台都映射到同一套对象上。暂时取不到的字段为 null，`meta.unavailable` 会说明原因，你的解析代码不会因此出错。
- **状态可查。** `GET https://api.okdata.online/v1/catalog/status` 不需要 key：哪些接口暂停或降级（最近的调用有一半以上失败），事故记录及计费说明，以及最近 30 天调用成功返回的比例；[状态页](/zh/status/)上也能看到。

有一个限制：翻页用的 cursor 有时效，翻到一半遇到故障，下一页可能也会失败；等一会儿重试，或者从第一页重新开始。

## 能扛过故障的任务

```python
import os, time, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

status = requests.get("https://api.okdata.online/v1/catalog/status", timeout=30).json()["data"]
state = status["live"]["status"].get("x.posts.search")
if state == "paused":
    raise SystemExit("X 搜索暂停中，稍后再试")
if state == "degraded":
    print("X 搜索降级中，可能需要重试")

def call(path, **params):
    for attempt in range(5):
        body = requests.get(f"https://api.okdata.online{path}", headers=H, params=params, timeout=90).json()
        if body["code"] == "ok":
            return body
        if body.get("retry") != "yes":          # not_found、invalid_params：不要重试
            raise RuntimeError(f"{body['code']}: {body['message']}")
        time.sleep(body.get("retry_after_seconds") or 2 ** attempt * 5)
    raise RuntimeError("仍然失败，去看状态页")

posts = call("/v1/x/search/posts", query="你的品牌", sort="latest")
```

## 该问服务商的四个问题

1. 平台改版后，你们一般会停多久？我怎么知道？
2. 故障期间失败的调用收不收钱？
3. 接口出错时会不会自动重试，重试要不要我付钱？
4. 接口修复以后，字段名会不会变？

[X 帖子搜索](/zh/apis/x/posts/search/)、[YouTube 视频评论](/zh/apis/youtube/videos/comments/list/)这些接口都遵循同样的规则。哪些错误码扣费、哪些值得重试，完整列表见[错误码](/zh/docs/errors/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [用平台官方 API 还是第三方社媒数据接口？](https://okdata.online/zh/answers/official-api-vs-third-party-social-data/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [智能体超时后重试工具调用，会不会被重复扣费？](https://okdata.online/zh/answers/agent-retry-charged-twice/)
- [按次计费的数据接口，会不会项目做到一半突然涨价？](https://okdata.online/zh/answers/data-api-price-changes/)
- [抓取社交媒体上的公开数据合法吗？](https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/jackwener/OpenCLI/issues/2197

更新于 2026-12-01
