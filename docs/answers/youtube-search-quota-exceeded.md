Canonical page: https://okdata.online/answers/youtube-search-quota-exceeded/

# The YouTube Data API search quota runs out after a few searches. How do I search more?

> YouTube's Data API allows 100 search.list calls a day by default. How to run more YouTube keyword searches: a per-page search API, a hybrid with videos.list, and costs.

**Short answer: **Run the searches through okdata's YouTube video search instead, which has no daily cap: $0.005 per page of about 20 videos with views and channel. Keep the official videos.list (1 quota unit) for likes and comment counts if you have a key, and the daily search limit stops mattering.

You track 30 keywords for a client and read five pages of results for each, every morning. That is 150 search calls a day. Google's [quota page](https://developers.google.com/youtube/v3/determine_quota_cost) gives a new project 100 `search.list` calls per day in a bucket of their own, and every extra page of results counts as another call. The tracker stops at keyword 21, and the quota resets at midnight Pacific time.

You can apply to Google for a higher quota, which means an audit of your app and a wait. Or you can move the searches somewhere that charges per page instead of capping them.

## Search without a daily cap

[YouTube video search](/apis/youtube/videos/search/) takes `query` and `sort` (`relevance`, `latest` or `most_viewed`) and returns about 20 videos a page: title, link, view count, channel, publish time and thumbnail. Page with `cursor`; each page is one call.

```bash
curl -s -G "https://api.okdata.online/v1/youtube/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=standing desk review" \
  -d sort=most_viewed \
  -d fields=id,title,published_at,metrics.views,author.name
```

| Daily job | Calls | Cost per day |
|---|---|---|
| 30 keywords × 1 page | 30 | $0.15 |
| 30 keywords × 5 pages | 150 | $0.75 |
| 1,000 results | 50 | $0.25 |

## The hybrid most teams end up with

Search results here leave `metrics.likes` and `metrics.comments` empty (null, listed in `meta.unavailable`). If you need them, pass the IDs to the official `videos.list`, which costs 1 unit for up to 50 IDs. The 150 daily searches turn into about 60 units of the 10,000 you have, and the search bucket goes unused.

If you would rather not hold a Google key at all, [YouTube video detail](/apis/youtube/videos/get/) returns likes and comment counts for $0.005 per video.

## Gotchas

- `latest` is not a strict date order; results still come by relevance. Sort by `published_at` yourself when recency matters; it can be worked out from labels like 3 weeks ago, so treat it as approximate.
- `view=full` adds `ext.length_s`, useful for telling Shorts-length clips from long videos.
- Every page is a separate call. For daily monitoring, stop paging once you reach videos you saw yesterday.
- Results mirror what YouTube's own search shows; there is no filter for region or upload date.

## When the official API is enough

For a handful of keywords a day, the free quota covers it, and you get Google's own filters such as `publishedAfter` and `regionCode`. Request more quota if your use fits YouTube's policies and you can wait for the review. For a keyword tracker across many topics, see the [content research solution page](/solutions/content-research/) and the [price list](/pricing/).

Every method's quota cost, and when the free quota is enough, are on [YouTube Data API quota and cost](/answers/youtube-data-api-quota-cost/); what 1,000 videos or comments cost by each route is on [the YouTube per-1,000 page](/answers/youtube-api-cost-per-1000/).

## Endpoints used

- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [How do I build a RAG chatbot over YouTube video transcripts?](https://okdata.online/answers/youtube-transcripts-rag-chatbot/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/60050100
- https://stackoverflow.com/questions/65703739

Updated 2026-12-18
