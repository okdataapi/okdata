Canonical page: https://okdata.online/answers/social-media-posts-cost-per-1000/

# What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?

> What 1,000 posts cost per platform (X, TikTok, YouTube, Instagram, Reddit, Douyin, Xiaohongshu and more): the official API's price or limit next to per-call prices and real page sizes.

**Short answer: **Through okdata keyword search, 1,000 posts cost $0.30 on X (against $5.00 on X's own API), $0.085 on TikTok, $0.25 on YouTube, $0.25 on Weibo and from $2.25 on Xiaohongshu, where pages can come back short. Each call is one page of results ($0.006 for about 20 X posts), and results already carry likes, comment counts and the author, so most jobs need no extra calls.

Say you are writing a launch report and want 1,000 posts per platform that mention the product. The bill depends on two numbers per platform: the price of one call and how many posts that call really returns. We ran each call once on 18 December 2026 and counted.

## 1,000 posts, platform by platform

| Platform and call | Official API | okdata per call | Posts per call (our run) | okdata 1,000 posts |
|---|---|---|---|---|
| X: [post search](/apis/x/posts/search/) | $5.00 ($0.005 per post read) | $0.006 | 20 | $0.30 |
| TikTok: [video search](/apis/tiktok/videos/search/) | Research API only, for approved non-profit researchers; not open to commercial use | $0.0025 | 30 | $0.085 |
| YouTube: [video search](/apis/youtube/videos/search/) | Free within quota: 100 search calls a day per project | $0.005 | 20 | $0.25 |
| Instagram: [hashtag posts](/apis/instagram/hashtags/posts/list/) | Free, through your own professional account: 30 hashtags in 7 days, recent posts from the last 24 hours | $0.005 | 10 | $0.50 |
| Reddit: [post search](/apis/reddit/posts/search/) | No public price; commercial use needs a separate agreement with Reddit | $0.005 | 25 | $0.20 |
| Weibo: [post search](/apis/weibo/posts/search/) | Keyword search only in Weibo's paid data API for approved companies ([details](/answers/weibo-official-api-2026/)) | $0.0025 | 10 | $0.25 |
| Bilibili: [video search](/apis/bilibili/videos/search/) | Not checked for this page | $0.0025 | 20 | $0.125 |
| Douyin: [video search](/apis/douyin/videos/search/) | Search needs a separate permission and is not for data services ([details](/answers/douyin-open-platform-api-access/)) | $0.022 | 7 | $3.146 |
| Xiaohongshu: [note search](/apis/xiaohongshu/notes/search/) | No notes API; the open platform serves shops ([details](/answers/xiaohongshu-open-platform-api/)) | $0.045 | 9, then 19 | about $3.21 (28 notes for two calls) |
| WeChat: [account articles](/apis/wechat_mp/accounts/articles/list/) | Only your own account's published articles ([details](/answers/wechat-mp-api-limits/)) | $0.022 | 10 | $2.20 |

The queries were "standing desk" and "standing desk review" for X, TikTok, YouTube and Reddit, #desksetup on Instagram, 露营装备 on Weibo, Bilibili and Douyin, 防晒霜 推荐 on Xiaohongshu, and one large news account on WeChat. Xiaohongshu is the one platform whose pages came back short: a full page holds up to 20 notes, so $2.25 is the floor, and a first page of 9 put our run above it. WeChat's list gives titles, links and times; the full text of an article is a [separate call](/apis/wechat_mp/articles/get/) at $0.022.

At full pages, 1,000 posts from each of X, TikTok, YouTube, Weibo, Bilibili, Douyin and Xiaohongshu come to $6.406.

Each platform has its own page with comments and the official limits in detail: [X](/compare/x-twitter-data-apis/), [TikTok](/answers/tiktok-api-cost-per-1000/), [YouTube](/answers/youtube-api-cost-per-1000/), [Instagram](/answers/instagram-api-cost-per-1000/), [Reddit](/answers/reddit-api-pricing-2026/), [Douyin](/answers/douyin-api-cost-per-1000/), [Xiaohongshu](/answers/xiaohongshu-note-search-api-price/) and [WeChat](/answers/wechat-official-account-api-price/).

## How other kinds of service bill

| Kind of service | How it bills | Cost of 1,000 posts | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page | Price per call ÷ posts per page × 1,000 | How many posts a page really returns on each platform |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or results | Monthly fee ÷ the posts the allowance covers × 1,000 | Usage below the allowance raises the real price per post |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run; whether empty or repeated results count |

The official API is the better choice when you also need to post, want X's full archive back to 2006, or only read your own accounts, which Instagram's and WeChat's own APIs serve at no cost.

## One page, trimmed

```bash
curl -G "https://api.okdata.online/v1/x/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query="your product" lang:en' \
  --data-urlencode 'sort=latest' \
  --data-urlencode 'fields=id,text,published_at,metrics.likes,author.username'
```

Pass `page.next_cursor` back as `cursor` for the next page. Every page is billed on its own, and the amount is in `meta.billing.amount`.

## Where the estimate goes wrong

- Platforms only let a keyword search go so deep. If you run out before 1,000, add a second sort order or narrower keywords rather than paging further.
- Full text and every image cost extra on some platforms: [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) is $0.045 per note. Fetch it only for the posts you will read in full.
- Metrics a platform hides come back as null and are listed in `meta.unavailable`.

If the posts feed a trend report, the [trend research guide](/solutions/trend-research/) shows how to group them. Open-source tools such as twscrape or MediaCrawler cost nothing per call but need accounts and upkeep, which is worth it mainly for one-off pulls by someone who enjoys the maintenance. Comments are priced the same way on [the comments page](/answers/social-media-comments-cost-per-1000/).

## Endpoints used

- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`: $0.005 per call · about 10 posts per page
- [Reddit post search](https://okdata.online/apis/reddit/posts/search/) `reddit.posts.search`: $0.005 per call · about 25 posts per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.022 per call · about 10 articles per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to search Reddit posts by keyword and collect their comments](https://okdata.online/guides/reddit-search-posts-and-comments/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)

## Sources

- [okdata docs: Billing](https://okdata.online/docs/billing/) (read 2026-11-12)
- [okdata docs: Pagination](https://okdata.online/docs/pagination/) (read 2026-11-12)
- [X API: pay-per-usage pricing](https://docs.x.com/x-api/getting-started/pricing) (read 2026-12-18)
- [YouTube Data API: Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost) (read 2026-12-18)
- [TikTok for Developers: Research API FAQ](https://developers.tiktok.com/doc/research-api-faq/) (read 2026-12-18)
- [Meta for Developers: Instagram Platform overview](https://developers.facebook.com/docs/instagram-platform/overview/) (read 2026-12-18)
- [Reddit Data API Terms (last revised 20 July 2026)](https://redditinc.com/policies/data-api-terms) (read 2026-12-18)

Updated 2026-12-18
