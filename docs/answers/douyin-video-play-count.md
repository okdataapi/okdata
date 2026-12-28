Canonical page: https://okdata.online/answers/douyin-video-play-count/

# Can I get the play count of Douyin videos through an API?

> Yes: the Douyin video play count endpoint returns the current plays, likes and shares of any public video by ID or link. Why other Douyin endpoints leave plays out, and what a batch costs.

**Short answer: **Yes, for other people's videos too. okdata's Douyin video play count endpoint returns a video's plays, likes and shares right now, by ID or link, for $0.0025 per video. Video detail, search and account video lists leave plays out (metrics.views is null and meta.unavailable says why), so call the play count endpoint for each video whose plays you need.

Yes. Douyin does not show plays on other people's videos in its app or website, but the [Douyin video play count](/apis/douyin/videos/metrics/) endpoint returns a video's current numbers by video ID or share link, for $0.0025 per video.

## What the play count endpoint returns

- `metrics.views`: plays;
- `metrics.likes` and `metrics.shares`;
- `published_at`: read from the video ID, accurate to within a minute. It is the upload time: a scheduled video goes public later, so to sort by publish time use `published_at` from the account's video list.

Nothing else comes back: no title, author or cover. Pair it with [video detail](/apis/douyin/videos/get/) for those. The numbers are as of the call; to track growth, read the same video again later, each read charged as one. When Douyin gives no play count for a video, `metrics.views` is null and `meta.unavailable` says why, rather than a misleading 0.

## Why other Douyin endpoints have no plays

[Video detail](/apis/douyin/videos/get/), [video search](/apis/douyin/videos/search/) and [account videos](/apis/douyin/users/videos/list/) carry what Douyin shows ordinary viewers: likes, comments, shares and saves, but not plays.

- `metrics.likes`, `metrics.comments`, `metrics.shares`, `metrics.favorites` (saves);
- `metrics.views` is null, with `"metrics.views": "platform"` in `meta.unavailable`.

So the usual pattern is: find videos with search or an account's list, then read plays for the ones you care about.

| Job | Calls | Cost |
|---|---|---|
| Plays for 200 videos | 200 | $0.50 |
| 200 videos found by keyword | 10 search pages | $0.22 |
| An account's latest videos | about 20 a page | $0.0025 per page |

## Example

```bash
curl -G "https://api.okdata.online/v1/douyin/metrics/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.douyin.com/video/7706732036270132480'
```

Give `id` or `url`. A missing or deleted video answers `not_found`.

## Once you have plays

- **Likes per play** says more about how well a video landed than likes alone.
- **Growth**: read the same video a few hours apart and compare.
- **Completion rate and audience**: only the creator's own creator center and Xingtu (巨量星图) for advertisers have these; no public endpoint does.

To compare content across many accounts, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/) `douyin.videos.metrics`: $0.0025 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [My Douyin scraper stopped working after a signature change. Should I fix it or switch to an API?](https://okdata.online/answers/douyin-scraper-broke-signature/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/linwenqiang/ai-workbench-3/issues/13
- https://github.com/Optima-Partner/sibada-feedback/issues/29

Updated 2026-11-12
