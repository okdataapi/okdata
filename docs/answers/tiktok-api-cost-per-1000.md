Canonical page: https://okdata.online/answers/tiktok-api-cost-per-1000/

# How much does it cost to get 1,000 TikTok videos or comments through an API?

> What 1,000 TikTok videos or comments cost through an API: what TikTok's official APIs allow, per-call prices and items per call from a real run, and how other services bill.

**Short answer: **On okdata, 1,000 TikTok videos from a keyword search cost $0.085 and 1,000 comments cost $0.05, because one call returns a page of 30 videos for $0.0025 or 50 comments for $0.0025. TikTok's own APIs don't sell this: the Research API is limited to approved non-commercial researchers at 1,000 requests a day, and the Display API reads only the videos of users who log in to your app.

A common brief: a brand wants the 1,000 newest TikTok videos for its product keyword, plus the first 50 comments under the 20 biggest ones, every week. On okdata that week costs $0.135: 34 search pages and 20 comment pages. The table below gives the same arithmetic for each kind of TikTok data, next to what TikTok's official APIs allow.

## What 1,000 TikTok videos and comments cost

| Job | Official TikTok API | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| Videos from a keyword search | Research API only: approved non-commercial researchers, 1,000 requests a day | $0.0025 | 30 | $0.085 |
| Videos under a hashtag | Research API only | $0.0035 | 20 | $0.175 |
| One account's videos | Display API: only users who log in to your app | $0.0025 | 10 | $0.25 |
| Comments on a video | Research API only | $0.0025 | 50 | $0.05 |

Per 1,000 is the price per call times the calls needed for 1,000 items, rounded up to whole calls. For approved researchers the [Research API](/answers/tiktok-research-api-access/) lists no price and returns up to 100 videos or comments a request, but TikTok's FAQ says creators, advertisers and commercial users are not eligible. That is why the official column reads "not open for commercial use" for most teams.

## How other kinds of service bill

| Kind of service | How it bills | How to work out 1,000 | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; each request returns one page | Price per call ÷ items a page really returns × 1,000 | Page size per endpoint, and whether search, comments and profiles cost the same |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of requests or credits | Monthly fee ÷ the items the full allowance returns | The per-item figure only holds if you use all of it; check how many credits one TikTok request uses |
| Pay-per-result scraping platforms | A rate per result or per 1,000 results, sometimes plus compute time | The rate per 1,000 results, plus compute where it is charged | Minimum charges per run, and whether replies and duplicates count as results |

## How we counted

On 18 December 2026 (Beijing time) we made one call to each endpoint with a test key and counted the items in each response:

- [Video search](/apis/tiktok/videos/search/) for "standing desk": 30 videos, charged $0.0025.
- [Hashtag videos](/apis/tiktok/hashtags/videos/list/) for #desksetup: 20 videos, charged $0.0035.
- [Account videos](/apis/tiktok/users/videos/list/) for @nasa: 10 videos, charged $0.0025.
- [Video comments](/apis/tiktok/videos/comments/list/) on a NASA video with 12,340 comments: 50 comments, charged $0.0025.

Every response said more pages were available. A page can hold fewer items than the full page size, as some of our test pages on other platforms did, so budget by what the first page of your own query returns. Prices in the table come from the live catalog; the amounts above are what the test calls were charged.

## Try it

```bash
curl -G "https://api.okdata.online/v1/tiktok/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=7716662698146073886"
```

Each response carries a cursor for the next page. New accounts usually get $0.20 of trial credit, enough to check the page sizes on your own keywords before you budget.

## Related

- [Who can get TikTok Research API access, and what are its daily limits?](/answers/tiktok-research-api-access/)
- [How do I export all the comments on a TikTok video to CSV or Excel?](/answers/export-tiktok-comments-csv/)
- [What 1,000 posts cost across X, TikTok and Chinese platforms](/answers/social-media-posts-cost-per-1000/)
- [What 1,000 comments cost across platforms](/answers/social-media-comments-cost-per-1000/)
- [What 1,000 Instagram posts, comments or profiles cost](/answers/instagram-api-cost-per-1000/)

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/) `tiktok.hashtags.videos.list`: $0.0035 per call · about 20 videos per page
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`: $0.0025 per call · about 10 videos per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Hashtag posts API](https://okdata.online/roles/topics-posts-list/)

## Sources

- [TikTok for Developers: Research Tools FAQ (quotas, who is eligible)](https://developers.tiktok.com/doc/research-api-faq/) (read 2026-12-18)
- [TikTok for Developers: Research API (eligibility)](https://developers.tiktok.com/products/research-api/) (read 2026-12-18)
- [TikTok for Developers: Display API overview (updated 26 November 2026)](https://developers.tiktok.com/doc/display-api-overview/) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.tiktok.com/doc/research-api-faq/

Updated 2026-12-18
