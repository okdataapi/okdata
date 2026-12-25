Canonical page: https://okdata.online/answers/douyin-hot-search-api/

# Is there an API for the Douyin hot search list?

> Get Douyin's hot search board (抖音热榜) as JSON with rank, keyword and heat value, how often to poll it, what it costs, and how to find the videos behind each topic.

**Short answer: **Yes. The okdata Douyin hot search endpoint returns the current board, about 50 rows with rank, keyword and heat value, in one call for $0.0025. Polling it every hour costs $0.06 a day, and the videos behind a topic are one video search away at $0.022 per page.

A newsroom wants a Slack message whenever a topic about their beat climbs into Douyin's top 10. A brand team wants a morning digest of the board with anything relevant to the category flagged. Both need the board as data on a schedule, and scraping the app's hot list page means signatures, device parameters and a browser. One API call returns the whole board as JSON.

## The endpoint

[Douyin hot search board](/apis/douyin/trends/list/) takes no parameters. One call returns the current main hot search list, about 50 rows, each with:

- `rank`, the position on the board;
- `name`, the hot word as Douyin shows it;
- `heat`, Douyin's hot value;
- `url`, a douyin.com search link for that word.

## What polling costs

| Frequency | Calls per day | Per day | Per 30 days |
|---|---|---|---|
| Every hour | 24 | $0.06 | $1.80 |
| Every 15 minutes | 96 | $0.24 | $7.20 |
| Hourly, plus 1 search page for 3 new topics a day | 27 | $0.126 | — |

## Example

```bash
curl -s "https://api.okdata.online/v1/douyin/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  | jq -r '.data.items[:10][] | "\(.rank). \(.name)  \(.heat)"'
```

To see the videos behind a hot word, pass `name` to [video search](/apis/douyin/videos/search/) with `sort=most_liked`.

## Things to know

- This is the main hot search board. The challenge board, the fastest-rising hotspots and the most-searched words of the last 24 hours come from [Douyin hotspot boards](/apis/douyin/hotspots/list/), with board=challenges, rising or searches; the challenge board is archived day by day at [Douyin hot challenges](/tools/hot-search/douyin/challenges/). The entertainment, society and music boards are not in the catalog.
- Most challenges on the challenge board are a #hashtag of the same name: [Douyin hashtag search](/apis/douyin/hashtags/search/) finds its ID by name, and [Douyin hashtag videos](/apis/douyin/hashtags/videos/list/) lists the videos under it, sort=popular for the most liked and latest for the newest.
- The first row can be a pinned topic Douyin places at the top; it may have no heat value, so `heat` is null. Rank follows the board's order.
- There is no history in the response. Store each snapshot with `meta.fetched_at` to build one.
- Rate limits apply per key; the `X-RateLimit-Remaining` header tells your poller how much burst is left before it should wait.

## Alternatives

The hot list in the Douyin app is free for a person to look at. Hot-list aggregator sites show several Chinese boards side by side and suit casual monitoring. 抖音热点宝 in the creator tools adds analysis for creators. For alerts and archives in your own systems, the API is simpler. Weibo's board is also available if you watch both ([Weibo hot search](/apis/weibo/trends/list/)); see [trend research](/solutions/trend-research/) for a combined setup.

## Endpoints used

- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin hotspot boards](https://okdata.online/apis/douyin/hotspots/list/) `douyin.hotspots.list`: $0.0025 per call · about 50 board entries per page
- [Douyin hashtag search](https://okdata.online/apis/douyin/hashtags/search/) `douyin.hashtags.search`: $0.022 per call · about 20 results per page
- [Douyin hashtag videos](https://okdata.online/apis/douyin/hashtags/videos/list/) `douyin.hashtags.videos.list`: $0.0025 per call · about 10 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I find viral Douyin videos in a product category?](https://okdata.online/answers/douyin-category-viral-videos/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [How do I give Claude access to Douyin data through MCP?](https://okdata.online/answers/claude-douyin-data-mcp/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/imsyy/DailyHotApi/issues/126
- https://github.com/newsnext/newsnow/issues/272

Updated 2026-12-16
