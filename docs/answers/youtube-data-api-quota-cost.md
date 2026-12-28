Canonical page: https://okdata.online/answers/youtube-data-api-quota-cost/

# Is the YouTube Data API free, and how much quota does each call cost?

> The YouTube Data API charges no money but rations use: 10,000 units a day plus 100 searches. What each call costs in quota, when that is enough, and the price per call beyond it.

**Short answer: **The YouTube Data API is free but rationed, and okdata is the paid route for what the ration does not cover: each Google Cloud project gets 100 search.list calls plus 10,000 quota units a day for everything else, most reads cost 1 unit and Google sells no extra quota, while okdata has no daily quota and charges $0.005 per page of 20 search results. For comments the official quota goes a long way: 1,000 comment threads take about 10 of the 10,000 daily units, against $0.125 on okdata.

Picture a brand team that tracks how its product is reviewed on YouTube: 40 keywords every morning with three pages of results each, the comments on the 20 newest review videos, and view counts for 500 videos it already follows. Before paying anyone, the question is whether Google's own API covers that for free. Mostly it does. The one wall is search.

## YouTube Data API quotas and costs, from Google's docs (read 18 Dec 2026)

Google prices the YouTube Data API in quota units, not money. By default a project gets "100 search.list calls, 100 videos.insert calls, and 10,000 units per day combined for all other endpoints", and the counters reset at midnight Pacific Time. Every request costs at least 1 unit, invalid ones included. The costs below come from Google's [Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) and the method references:

| Method | Quota cost | Notes |
|---|---|---|
| `search.list` | 1 per call, from its own bucket of 100 a day | Every further page of results is another call |
| `videos.list` | 1 unit | Up to 50 video IDs per request |
| `channels.list`, `playlistItems.list`, `playlists.list` | 1 unit | Channel details and upload lists |
| `commentThreads.list`, `comments.list` | 1 unit | Up to 100 threads a page (default 20); public comments need only an API key |
| `liveChatMessages.list` | 5 units | |
| `captions.list` | 50 units | |
| `captions.download` | 200 units | Needs permission to edit that video's captions |
| `captions.insert`, `captions.update` | 400 and 450 units | |
| Most writes (insert, update, delete, rate) | 50 units | `videos.insert` has its own bucket of 100 a day |

There is no paid tier and no price list. To go past the default, Google asks you to pass an API compliance audit and then file the Audit and Quota Extension Form, as its [audit guide](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits) explains.

## When the free quota is enough

- **Comments on videos you already know.** At 100 threads a page, 1,000 comment threads take about 10 units, so the 10,000 daily units cover a lot of comment pulling.
- **Stats for a list of videos.** `videos.list` takes 50 IDs per call for 1 unit, so views and likes for 500 videos cost 10 units.
- **Not search at volume.** 100 `search.list` calls a day is the cap, whatever you do with the other 10,000 units. With 40 keywords and three pages each, the brand team above needs 120 calls a morning and stops at the 100th. Here is [what to do when the search quota runs out](/answers/youtube-search-quota-exceeded/).
- **Not captions of other people's videos.** `captions.download` needs edit rights on the video, so it fails on videos you do not manage ([why it returns 403](/answers/youtube-captions-download-403/)).

## What the same jobs cost on okdata

okdata has no daily quota. Each call is priced instead and returns one page:

| Job | YouTube Data API | okdata |
|---|---|---|
| 120 keyword searches in a day, one page each | 100 calls, then wait for midnight PT | $0.60 with [video search](/apis/youtube/videos/search/) |
| 1,000 comments on one video | About 10 units, no charge | $0.125 (50 pages of [video comments](/apis/youtube/videos/comments/list/)) |
| One page of uploads from 50 channels | 50 units, no charge | $0.125 with [channel videos](/apis/youtube/channels/videos/list/), 30 videos a page |
| Details of 500 known videos | 10 units, no charge | $2.50 with [video details](/apis/youtube/videos/get/) |

Read fairly, the official API is the cheaper choice for comments and stats on videos you already know. okdata earns its price on search past 100 calls a day, on projects that cannot wait for a quota audit, and when the same script also reads X, TikTok and Reddit with one key.

## Try it

```bash
curl -G "https://api.okdata.online/v1/youtube/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=standing desk review"
```

You get one page of 20 videos with titles, links, channels and view counts, plus a cursor for the next page. New accounts usually get $0.20 of trial credit, and every endpoint's price is on the [pricing page](/pricing/).

## Related

- [What 1,000 YouTube videos and comments cost](/answers/youtube-api-cost-per-1000/), official quota and per-page prices side by side.
- [The YouTube search quota runs out after a few searches](/answers/youtube-search-quota-exceeded/): a hybrid that keeps `videos.list` for stats.
- [Official APIs or a data API?](/compare/official-apis-vs-data-apis/) How the two compare on access, limits and price.

## Endpoints used

- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`: $0.0025 per call · about 30 videos per page
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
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
- [YouTube Data API Overview: quota usage (last updated 3 Dec 2026)](https://developers.google.com/youtube/data/getting-started) (read 2026-12-18)
- [YouTube Data API reference: search.list](https://developers.google.com/youtube/data/reference/rest/v3/search/list) (read 2026-12-18)
- [YouTube Data API reference: commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (read 2026-12-18)
- [YouTube Data API reference: videos.list](https://developers.google.com/youtube/data/reference/rest/v3/videos/list) (read 2026-12-18)
- [YouTube Data API reference: captions.download](https://developers.google.com/youtube/data/reference/rest/v3/captions/download) (read 2026-12-18)
- [YouTube API Services: quota and compliance audits (last updated 23 Nov 2026)](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.google.com/youtube/data/determine_quota_cost
- https://developers.google.com/youtube/data/getting-started

Updated 2026-12-18
