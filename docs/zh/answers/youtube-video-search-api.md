网页版：https://okdata.online/zh/answers/youtube-video-search-api/

# 有没有不受每天搜索次数限制的 YouTube 搜索 API？能只搜某一个频道吗？

> 按关键词搜 YouTube 视频，每条结果带播放数和频道；也能只在某个频道的视频里搜，没有每日配额。附 2026-11-30 实跑结果、Python 代码和价格。

**简短回答：**用 okdata 社媒数据 API 的 YouTube 视频搜索，传一个关键词，每页约 20 条视频，带标题、频道、播放数和链接，每页 $0.005，没有每日配额，也不用建 Google Cloud 项目。要在某个频道里搜，先用 YouTube 频道视频接口按发布时间列出这个频道的视频（每页约 30 条，$0.0025），再自己按标题筛：两页 60 条视频一共 $0.005。官方 Data API 的 search.list 有 channelId 参数，也能做，但每翻一页都要占一次本来就不多的搜索额度；改读频道的上传播放列表，每页只要 1 个单位。

问「YouTube 搜索 API」的，多半是想做两件事里的一件：像搜索框那样全站搜关键词，或者只在某个频道里搜，比如「MKBHD 所有讲 iPhone 的视频」。两件事用 okdata 的两个接口加几行 Python 就能做。

## 全站按关键词搜

一次调用返回一页，约 20 条，顺序和 YouTube 的相关度排序一致：

```python
import os, requests

r = requests.get(
    "https://api.okdata.online/v1/youtube/videos/search",
    params={"query": "air fryer review"},
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=60,
)
for v in r.json()["data"]["items"]:
    print(v["metrics"]["views"], v["author"]["name"], v["title"])
```

2026-11-30 实跑，搜「air fryer review」（空气炸锅测评）返回 20 条，花了 $0.005。前五条：

| 播放 | 频道 | 标题 |
|---|---|---|
| 106,223 | The Barbecue Lab | Best Air Fryer for 2026? I Tested 9 … |
| 2,109 | Meem Reviews & Tips | Air Fryers I'd Buy After 8 Years of Testing … |
| 38,072 | Empowered Cooks | Which Air Fryer Is Best? 2026 Buying Guide … |
| 1,262,561 | Project Farm | I've Never Seen An Air Fryer This Good! |
| 31,314 | Sprint Kitchen | Best Non Toxic Air Fryers (Black Friday 2026) |

相关度不等于热度：2,109 播放的视频排在 126 万播放的前面。做出海选品、找测评博主时，想看播放最高的，就多翻几页（用 `cursor`，每页单独计费），再自己按 `metrics.views` 排序。搜索结果里的发布时间是从 YouTube 显示的「2 周前」换算的，只能当大概；留下来的视频再用 [YouTube 视频详情](/zh/apis/youtube/videos/get/) 查准确的发布时间和点赞。

## 只在一个频道里搜

按频道 handle 或频道 ID 列出视频，最新的在前，再自己筛：

```python
def channel_videos(handle, pages=2):
    cursor, out = None, []
    for _ in range(pages):
        params = {"username": handle, **({"cursor": cursor} if cursor else {})}
        d = requests.get("https://api.okdata.online/v1/youtube/channels/videos/list",
                         params=params, headers=HEADERS, timeout=60).json()
        out += d["data"]["items"]
        cursor = d["page"].get("next_cursor")
        if not cursor:
            break
    return out

hits = [v for v in channel_videos("mkbhd") if "iphone" in v["title"].lower()]
```

2026-11-30 实跑，两页拿到 MKBHD 最近 60 条视频（最早到 2026 年 2 月初），$0.005。标题里有「iPhone」的有 4 条，其中《iPhone 18 Pro/Duo Impressions: Mogged》约 2800 万播放，《iPhone Duo Review: First Generation Fun!》约 1300 万。频道列表里的播放数是 YouTube 页面上那种取整的写法（「13M views」），要准确数字再查视频详情。

自己筛还有个好处：可以同时匹配几个词、用正则、或者连简介一起搜，这些搜索框做不到。

## 用官方 Data API 怎么做

`search.list` 有 `channelId` 参数，也能在频道内搜。问题在额度：搜索调用占的是每天一小份单独的搜索额度，和其他接口共用的 10,000 单位分开算，每多翻一页就多一次搜索。用 `playlistItems.list` 读频道的上传播放列表，每页只要 1 个单位，所以「频道内搜索」不管用哪家，都是读列表再筛更省。详见[为什么 YouTube 搜索配额总是不够用](/zh/answers/youtube-search-quota-exceeded/)。

## 花多少钱

- 关键词搜 5 页（约 100 条视频）：$0.025
- 一个频道最近 300 条视频（10 页）：$0.025
- 其中 50 条查准确数据：$0.25

要找频道而不是视频，看 [YouTube 频道搜索 API](/zh/answers/youtube-channel-search-api/)。注册送试用额度，可以先跑一遍。

## 用到的接口

- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频
- [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次
- [YouTube 频道搜索](https://okdata.online/zh/apis/youtube/channels/search/) `youtube.channels.search`：$0.005/次 · 每页约 20 个账号

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [怎么用 API 按关键词搜 YouTube 频道，顺带拿到订阅数？](https://okdata.online/zh/answers/youtube-channel-search-api/)
- [怎么用 YouTube 视频字幕做一个 RAG 问答机器人？](https://okdata.online/zh/answers/youtube-transcripts-rag-chatbot/)
- [找 YouTube 博主合作前，怎么看他的订阅者现在还看不看新视频？](https://okdata.online/zh/answers/youtube-views-per-subscriber-sponsorship/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

- [YouTube Data API: Search: list (channelId, q, type, quota impact)](https://developers.google.com/youtube/v3/docs/search/list) (读取于 2026-11-17)
- [YouTube Data API: Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost) (读取于 2026-11-17)
- [YouTube Data API: PlaylistItems: list](https://developers.google.com/youtube/v3/docs/playlistItems/list) (读取于 2026-11-17)

这个问题出现过的地方（读取于 2026-11-17）：

- https://developers.google.com/youtube/v3/docs/search/list

更新于 2026-11-30
