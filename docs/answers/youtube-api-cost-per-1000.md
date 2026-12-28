Canonical page: https://okdata.online/answers/youtube-api-cost-per-1000/

# How much does it cost to get 1,000 YouTube videos or comments through an API?

> What 1,000 YouTube search results, channel uploads or comments cost: free within Google's quota, or priced per page through a data API, with page sizes counted on 18 Dec 2026.

**Short answer: **On okdata, 1,000 YouTube videos from keyword search cost $0.25, 1,000 from channel upload lists $0.085 and 1,000 comments $0.125, because each call returns one page: 20 search results for $0.005, 30 uploads for $0.0025 or 20 comments for $0.0025. The official YouTube Data API charges no money for the same reads; its limit is quota, with search capped at 100 calls a day per project.

Say you need 1,000 review videos about standing desks and 1,000 comments from the most-watched one for a sentiment report. What that costs depends less on YouTube than on how the service you use counts: per call, per credit or per result. Below are the numbers for each route, with page sizes we counted rather than assumed.

## What 1,000 YouTube videos and comments cost

| Job | Official YouTube Data API | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| Videos from a keyword search ([video search](/apis/youtube/videos/search/)) | No charge; capped at 100 `search.list` calls a day per project, and every page is a call | $0.005 | 20 | $0.25 |
| Videos from a channel's uploads ([channel videos](/apis/youtube/channels/videos/list/)) | No charge; 1 quota unit per page of a list call, out of 10,000 a day | $0.0025 | 30 | $0.085 |
| Comments on a video ([video comments](/apis/youtube/videos/comments/list/)) | No charge; 1 unit per `commentThreads.list` call of up to 100 threads, so about 10 units | $0.0025 | 20 | $0.125 |

okdata's per-1,000 figures round up to whole calls: 1,000 channel uploads at 30 a page take 34 calls. The official column is from Google's [Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) and the [commentThreads.list reference](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list), read on 18 December 2026. Google sells no extra quota, so past the daily limits the official price is not higher, it is simply unavailable until the next day or a quota audit.

For stats on videos you already know, Google's `videos.list` is the better deal: up to 50 IDs per call for 1 unit. On okdata each [video detail](/apis/youtube/videos/get/) call is $0.005, so 1,000 videos come to $5.00.

## How other kinds of service bill

Three other ways to buy YouTube data are common. None of them has one YouTube rate that holds across sellers, so work the number out from how each one bills:

| Kind of service | How it bills | How to work out 1,000 | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A fixed price per request; one request returns one page | Price per call ÷ items on a page × 1,000 | How many items a page really returns for your query, and whether search, comments and details are priced differently |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of requests or credits | Monthly fee ÷ the items the full allowance returns | Whether you will use it all: a plan used halfway costs twice the unit price you worked out |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute or proxy usage | The per-1,000 rate, plus compute and proxy usage where they are charged | Minimum charges per run, and runs that return fewer results than you asked for |

## How we counted

On 18 December 2026 we made one call to each endpoint with a test key and counted the items that came back:

- A search for "standing desk review" returned 20 videos with title, channel and view count, and was charged $0.005.
- NASA's channel uploads returned 30 videos, charged $0.0025.
- The first page of comments on a review video with about 2.96 million views returned 20 top-level comments, each with its like and reply counts, charged $0.0025.

Per 1,000 is the price per call divided by the items per call, times 1,000, rounded up to whole calls. Page sizes can differ by query; the counts above are what these calls returned.

## Try it

```bash
curl -G "https://api.okdata.online/v1/youtube/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=wZi903mkis0
```

New accounts usually get $0.20 of trial credit. To go past one page, pass the cursor from the answer; [Export YouTube comments to CSV](/answers/export-youtube-comments-csv/) has a script that pages through a whole video.

## Related

- [Is the YouTube Data API free?](/answers/youtube-data-api-quota-cost/) Every method's quota cost and when the free quota is enough.
- [What 1,000 posts cost across X, TikTok, YouTube and more](/answers/social-media-posts-cost-per-1000/)
- [What 1,000 comments cost across platforms](/answers/social-media-comments-cost-per-1000/)
- [The YouTube search quota runs out after a few searches](/answers/youtube-search-quota-exceeded/)

## Endpoints used

- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page
- [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`: $0.0025 per call · about 30 videos per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [Is there a YouTube search API without the 100-searches-a-day limit, and can it search inside one channel?](https://okdata.online/answers/youtube-video-search-api/)
- [How do I build a RAG chatbot over YouTube video transcripts?](https://okdata.online/answers/youtube-transcripts-rag-chatbot/)
- [How do I check whether a YouTube channel's subscribers still watch its new videos before sponsoring it?](https://okdata.online/answers/youtube-views-per-subscriber-sponsorship/)
- [How do I track clip views on TikTok, YouTube Shorts, Instagram Reels and X to pay clippers per 1,000 views?](https://okdata.online/answers/clipper-payout-view-tracking/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

- [YouTube Data API: Quota Calculator (last updated 3 Dec 2026)](https://developers.google.com/youtube/data/determine_quota_cost) (read 2026-12-18)
- [YouTube Data API reference: commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (read 2026-12-18)
- [YouTube Data API reference: videos.list](https://developers.google.com/youtube/data/reference/rest/v3/videos/list) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.google.com/youtube/data/determine_quota_cost

Updated 2026-12-18
