Canonical page: https://okdata.online/answers/social-media-comments-cost-per-1000/

# How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?

> What 1,000 comments cost on TikTok, YouTube, Instagram, X, Reddit, Douyin and Xiaohongshu: the official API's price or limit, per-call prices, real page sizes and a script that stops at 1,000.

**Short answer: **On okdata, 1,000 TikTok comments cost $0.05, Douyin $0.125, Bilibili $0.125, YouTube $0.125 and Xiaohongshu $4.50. You pay per page of comments, not per comment, so the page size matters as much as the price: a TikTok page holds about 50 comments for $0.0025, a Xiaohongshu page about 10 for $0.045.

A thousand comments is roughly what it takes to see patterns in how people talk about a product: the complaints that repeat, the questions nobody answers, the words buyers use. Collecting them costs $0.05 on TikTok and $4.50 on Xiaohongshu, with the other platforms in between or close to it.

## Price per 1,000 comments

Each comment endpoint charges per call, and one call returns one page. Platforms put different numbers of comments on a page, which is why the cost per comment varies more than the call price suggests. The counts below are from one call each on 18 December 2026, on posts with hundreds to thousands of comments.

| Platform and call | Official API | okdata per call | Comments per call (our run) | okdata 1,000 comments |
|---|---|---|---|---|
| TikTok: [video comments](/apis/tiktok/videos/comments/list/) | Research API only, for approved non-profit researchers (up to 100 comments a request, 1,000 requests a day); not open to commercial use | $0.0025 | 50 | $0.05 |
| YouTube: [video comments](/apis/youtube/videos/comments/list/) | Free within quota: 1 unit per call of up to 100 comment threads, 10,000 units a day | $0.0025 | 20 | $0.125 |
| Instagram: [post comments](/apis/instagram/posts/comments/list/) | Only on posts your own professional account owns | $0.005 | 8 and 11 (two posts) | about $0.53 |
| X: [post replies](/apis/x/posts/replies/list/) | $5.00 (replies are post reads at $0.005 each) | $0.0035 | 36 | about $0.07 |
| Reddit: [post comments](/apis/reddit/posts/comments/list/) | No public price; commercial use needs a separate agreement with Reddit | $0.0025 | 8, replies included | about $0.31 |
| Douyin: [video comments](/apis/douyin/videos/comments/list/) | Only for accounts that authorize your app; data-service apps are not allowed | $0.0025 | 20 | $0.125 |
| Bilibili: [video comments](/apis/bilibili/videos/comments/list/) | Not checked for this page | $0.0025 | 20 | $0.125 |
| Xiaohongshu: [note comments](/apis/xiaohongshu/notes/comments/list/) | No comments API for outside developers | $0.045 | 10 | $4.50 |

Instagram and Reddit pages came back below their full size (15 and 10), so their per-1,000 figures use what we actually got. Each platform's page goes further, with the official limits in detail: [TikTok](/answers/tiktok-api-cost-per-1000/), [YouTube](/answers/youtube-api-cost-per-1000/), [Instagram](/answers/instagram-api-cost-per-1000/), [X](/compare/x-twitter-data-apis/), [Reddit](/answers/reddit-api-pricing-2026/), [Douyin](/answers/douyin-api-cost-per-1000/) and [Xiaohongshu](/answers/xiaohongshu-note-search-api-price/).

## How other kinds of service bill

| Kind of service | How it bills | Cost of 1,000 comments | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page of comments | Price per call ÷ comments per page × 1,000 | Comments per page on each platform, and whether replies come in the same page |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or results | Monthly fee ÷ the comments the allowance covers × 1,000 | Usage below the allowance raises the real price per comment |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run; whether replies count as results |

A realistic Douyin job, one keyword search and then 250 comments from each of 20 videos (5,000 comments), comes to $0.647.

## Stop at exactly what you need

```python
import os, requests
from decimal import Decimal

URL = "https://api.okdata.online/v1/douyin/list/video_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def collect(video_id, target=1000):
    comments, cursor, spent = [], None, Decimal("0")
    while len(comments) < target:
        params = {"id": video_id, "sort": "hot", **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        comments += body["data"]["items"]
        spent += Decimal(body["meta"]["billing"]["amount"])
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return comments[:target], spent
```

## Things that change the bill

- A video with 120 comments stops after a few pages and costs less than the table says.
- Most of these endpoints return top-level comments with a reply count; Reddit's returns replies in the same list.
- Only public comments come back. A deleted video returns `not_found`.

## Other routes

For YouTube alone, the [official YouTube Data API](https://developers.google.com/youtube/data/getting-started) is free within its default daily quota, and listing comments is a cheap read there; if you already have a Google Cloud project, start with it ([what each call uses](/answers/youtube-data-api-quota-cost/)). Open-source crawlers such as MediaCrawler can collect Douyin, Bilibili and Xiaohongshu comments with your own logged-in account, at no cost per call but with your time and account at stake. For the analysis side, see [word-of-mouth research](/solutions/word-of-mouth/); every price lives on the [pricing page](/pricing/).

## Endpoints used

- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`: $0.005 per call · about 15 comments per page
- [X post replies](https://okdata.online/apis/x/posts/replies/list/) `x.posts.replies.list`: $0.0035 per call · about 35 posts per page
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`: $0.0025 per call · about 10 comments per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Instagram API in Python: profiles, posts and comments (2026)](https://okdata.online/guides/instagram-api-python/)
- [How to search Reddit posts by keyword and collect their comments](https://okdata.online/guides/reddit-search-posts-and-comments/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [Is there an MCP or API version of MediaCrawler for AI agents?](https://okdata.online/answers/mediacrawler-mcp-for-ai-agents/)

## Sources

- [okdata docs: Billing](https://okdata.online/docs/billing/) (read 2026-11-12)
- [okdata docs: Pagination](https://okdata.online/docs/pagination/) (read 2026-11-12)
- [TikTok for Developers: Research API FAQ](https://developers.tiktok.com/doc/research-api-faq/) (read 2026-12-18)
- [YouTube Data API: commentThreads.list](https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list) (read 2026-12-18)
- [YouTube Data API: Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) (read 2026-12-18)
- [Meta for Developers: Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/overview/) (read 2026-12-18)
- [X API: pay-per-usage pricing](https://docs.x.com/x-api/getting-started/pricing) (read 2026-12-18)
- [Reddit Data API Terms (last revised 20 July 2026)](https://redditinc.com/policies/data-api-terms) (read 2026-12-18)

Updated 2026-12-18
