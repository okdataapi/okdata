Canonical page: https://okdata.online/answers/how-fresh-is-social-media-api-data/

# How fresh is the data from a social media API?

> How current the numbers from a social data API are for Douyin and Weibo hot lists, TikTok videos and X posts, how to tell from each response, and what refreshing costs.

**Short answer: **On okdata a call reads the platform when you make it, unless the same request was answered a short while ago: then the result cache answers with that earlier read (up to 30 minutes old for lists, 1 hour for one post, 6 hours for a profile). Every response records when the data was read and whether the cache answered. Refreshing a TikTok video's stats costs $0.0025, an X post $0.0025, and the Douyin hot search list $0.0025.

A report says a competitor's video has 1.2 million views. As of when? If nobody can answer, the number is not much use, and arguments about view counts that look wrong usually come down to two readings taken at different times. Freshness is a property of each response, so the useful habit is to keep the timestamp with the number.

## What each response tells you

- `meta.fetched_at`: when the data was read from the platform.
- `meta.cached`: `true` when the result cache answered with an earlier read of the same request instead of a fresh one; `fetched_at` is then that earlier read.

Every metric in the response is a snapshot as of `fetched_at`. Likes keep rising after you read them; nothing updates in place.

```bash
curl -s -G "https://api.okdata.online/v1/x/get/post" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://x.com/user/status/1850000000000000000' \
  | jq '{fetched_at: .meta.fetched_at, cached: .meta.cached, metrics: .data.item.metrics}'
```

## How fresh do you need it, and what it costs

| Use | Endpoint | Refresh | Cost |
|---|---|---|---|
| Hot search tracking | [Douyin hot search board](/apis/douyin/trends/list/) | hourly for a day | $0.06 |
| Same for Weibo | [Weibo hot search](/apis/weibo/trends/list/) | hourly for a month | $1.80 |
| Campaign video stats | [TikTok video detail](/apis/tiktok/videos/get/) | 100 videos daily for 30 days | $7.50 |
| A viral post's reach | [X post detail](/apis/x/posts/get/) | hourly for 6 hours | $0.015 |

Most reporting needs daily numbers. Hot lists are the exception: they turn over within hours, so an hourly snapshot is what makes a history worth having.

## Things that look like staleness but are not

- **Platform-side delay.** Some platforms update public counts on their own schedule. Two reads a minute apart can differ by more than the real change, or not at all.
- **Hidden numbers.** When a platform does not show a metric publicly, it comes back null and `meta.unavailable` names it. A null is not an old value.
- **The result cache.** The same request sent again within a short while gets the earlier read back, with `meta.cached: true`: up to 30 minutes for a list or search, 1 hour for one post or product, 6 hours for a profile. Polling one post every 15 minutes therefore returns a new reading about once an hour. The [requests page](/docs/requests/#result-cache) lists every lifetime.
- **Your own cache.** A spreadsheet or dashboard that stores old responses will show old numbers. Show `fetched_at` next to every figure.

If you track numbers over time, poll at a fixed interval and store each snapshot with its timestamp, instead of overwriting the last value. The [trend research guide](/solutions/trend-research/) shows that pattern for hot lists.

## Endpoints used

- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call
- [X post detail](https://okdata.online/apis/x/posts/get/) `x.posts.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)

## Sources

- [okdata docs: Requests and responses (meta.fetched_at, meta.cached)](https://okdata.online/docs/requests/) (read 2026-11-12)

Updated 2026-11-20
