Canonical page: https://okdata.online/answers/douyin-video-search-api/

# Is there an API to search Douyin videos by keyword?

> Search Douyin (Chinese TikTok) videos by keyword through an API: sort orders, the fields each video comes with, cost per page and per 1,000 videos, and the limits.

**Short answer: **Yes. The okdata Douyin video search endpoint takes a keyword and returns about 7 videos per call, sorted by relevance, latest or most liked, each with caption, likes, comments, shares, saves, hashtags and the author, for $0.022 a call. 1,000 videos take 143 calls and cost $3.146.

A marketer wants every Douyin video about "露营装备" from the last two weeks, ranked by likes, to see which angles and formats work. Douyin's web search needs a logged-in session, throws image captchas after a few queries, and scrapers often return an empty list once that happens, without saying why. Yes, there is: an API call per page of results returns them as JSON, sortable by likes.

## The endpoint

[Douyin video search](/apis/douyin/videos/search/) takes `query` and an optional `sort`:

- `relevance` (default), what Douyin ranks first;
- `latest`, newest first, for monitoring;
- `most_liked`, for finding what already worked.

Each video comes with its ID and link, caption (`text`), publish time, likes, comments, shares, saves (`favorites`), hashtags, image URLs for photo posts, and the author's ID, name and verification. Follow `page.next_cursor` for more pages.

## Cost

| Videos | Calls | Cost |
|---|---|---|
| 100 | 5 | $0.11 |
| 1,000 | 143 | $3.146 |
| 10 keywords × 3 pages, daily for a month | 900 | $19.80 |

Single-video lookups ([video detail](/apis/douyin/videos/get/)) are much cheaper, $0.0025 each, so search to discover and use detail to refresh.

## Example

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' \
  --data-urlencode 'sort=most_liked' \
  --data-urlencode 'fields=id,text,published_at,metrics.likes,metrics.comments,author.name'
```

## Limits to plan for

- **No play counts in search results.** `metrics.views` is usually null, and `meta.unavailable` says the platform hides it. For plays, call [Douyin video play count](/apis/douyin/videos/metrics/) on the videos you pick, $0.0025 each.
- **No titles.** Douyin videos have captions, not titles, so `title` is null and the caption is in `text`.
- **No date filter parameter.** Sort by `latest` and stop paging when `published_at` passes your cutoff.
- **Follower counts are not in search results.** Look authors up with [account profile](/apis/douyin/users/get/) ($0.0025).
- Search depth per keyword is limited by Douyin. Narrower keywords widen coverage.

## Alternatives

Douyin's open platform gives authorized access to your own account's data, not search over everyone's videos. 巨量算数 (Ocean Engine's free keyword tool) shows search trends for a keyword, not the videos. Open-source tools like MediaCrawler and TikTokDownloader can search with a logged-in session if you are ready to handle captchas. For a full research workflow, see [content research](/solutions/content-research/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://developer.open-douyin.com/product/search
- https://github.com/jiji262/douyin-downloader/issues/226

Updated 2026-11-12
