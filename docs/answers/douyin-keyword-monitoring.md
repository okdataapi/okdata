Canonical page: https://okdata.online/answers/douyin-keyword-monitoring/

# How do I monitor brand mentions on Douyin and get new videos every day?

> Watch a brand, product or campaign keyword on Douyin: pull the newest videos daily, keep only the last 24 hours, flag the ones taking off, and keep the bill predictable.

**Short answer: **Search each keyword on okdata with sort=latest once a day and stop paging when videos get older than your last run. A keyword usually needs one or two pages at $0.022 each, so 10 keywords at two pages a day cost $13.20 a month; refreshing a new video's numbers later costs $0.0025.

A brand team wants every new Douyin video that mentions its name, its flagship product or a campaign hashtag in a morning report, with the ones gaining traction on top, so they can comment, reach out to the creator or flag a problem before it spreads. Douyin's own search has a publish-time filter, but tools that use it report results from far outside the chosen window, and relevance ranking mixes old hits with new uploads. A daily search sorted by newest, cut off at the time of your last run, gives exactly that list.

## The method

Use [Douyin video search](/apis/douyin/videos/search/) with `sort=latest`:

1. Run each keyword once a day (hourly during a launch or a crisis).
2. Keep videos whose `published_at` is after the last run; ignore IDs you already stored.
3. Stop paging when a page reaches older videos.
4. Rank the new ones by likes, comments and shares, and send the list on.

There is no date parameter to rely on, and none is needed: sorting by latest and cutting at a timestamp is exact.

## Cost

| Setup | Calls per day | Per day | Per 30 days |
|---|---|---|---|
| 1 keyword, usually 1 page | 1 | $0.022 | $0.66 |
| 10 keywords, 2 pages each | 20 | $0.44 | $13.20 |
| plus 2 comment pages on 3 hot videos a day | 6 | $0.015 | $0.45 |

To follow how a video develops over the following days, refresh it with [video detail](/apis/douyin/videos/get/) at $0.0025; that is far cheaper than searching again.

## Script

```python
import os, requests, datetime as dt

URL = "https://api.okdata.online/v1/douyin/search/videos"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%S")
params, fresh = {"query": "某品牌 新品", "sort": "latest"}, []

for _ in range(3):  # page cap
    body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
    items = body["data"]["items"]
    fresh += [v for v in items if v["published_at"] >= since]
    if not body["page"]["has_more"] or (items and items[-1]["published_at"] < since):
        break
    params["cursor"] = body["page"]["next_cursor"]
fresh.sort(key=lambda v: v["metrics"]["likes"] or 0, reverse=True)
```

## Expect these

- Search matches loosely. Short brand names catch unrelated videos; add a product word or filter captions in code.
- Play counts are not public; rank by likes, comments and shares.
- Follower counts are not in search results. To flag big creators, look authors up with [account profile](/apis/douyin/users/get/).
- A page with nothing new still costs one call. Match frequency to how fast the keyword moves.

## Alternatives

巨量算数 shows how search interest in a keyword moves over time, a good companion that does not list videos. Social listening suites cover Douyin with dashboards and alerts for teams that want no code. For a combined Douyin, Xiaohongshu and Weibo setup, see [word-of-mouth monitoring](/solutions/word-of-mouth/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I export Douyin video comments for sentiment analysis?](https://okdata.online/answers/douyin-export-comments-sentiment/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/qsoyq/rssapi/pull/77
- https://github.com/Sakeroux168/video_bug/pull/37

Updated 2026-11-12
