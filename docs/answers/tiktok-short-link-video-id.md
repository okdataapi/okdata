Canonical page: https://okdata.online/answers/tiktok-short-link-video-id/

# How do I get the video ID and data from a vm.tiktok.com short link?

> Turn vm.tiktok.com and vt.tiktok.com short links into the TikTok video ID, full URL and stats in one call, why resolving redirects yourself breaks, and what it costs.

**Short answer: **Pass the short link as url to okdata's TikTok video detail (/v1/tiktok/get/video). vm.tiktok.com and vt.tiktok.com links are resolved for you, and the response carries the numeric video ID, the full URL, the caption, the author and the stats for $0.0025 a link. 500 links cost $1.25.

Creators fill in your campaign form from their phones, so most of the links you get look like `https://vm.tiktok.com/ZMhvqjqjq/`. Your reporting needs the video ID, and that needs to be in a database, not behind a redirect. The obvious fix is to follow the redirect yourself. From a laptop that usually works. From a server, TikTok often answers the redirect request with a login wall, a region page or a bot check, and your regex finds nothing.

## One call instead

[TikTok video detail](/apis/tiktok/videos/get/) accepts the short link as `url` and does the resolving:

```bash
curl -s -G "https://api.okdata.online/v1/tiktok/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://vm.tiktok.com/ZMhvqjqjq/" \
  -d fields=id,url,text,published_at,author.username,metrics
```

The response's `data.item.id` is the video ID, and `data.item.url` is the canonical `tiktok.com/@handle/video/…` address. You also get plays, likes, comments, shares and saves, so the same call fills your report.

## Link formats that work

| Link | Example |
|---|---|
| Short link from the share button | `https://vm.tiktok.com/…` or `https://vt.tiktok.com/…` |
| Full video link | `https://www.tiktok.com/@user/video/7305085486984858894` |
| Photo post | `https://www.tiktok.com/@user/photo/…` |
| Mobile web | `https://m.tiktok.com/…/video/…` |

Full links are parsed locally, so tracking parameters such as `?is_from_webapp=1` do no harm.

## Cost

| Links | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.0025 |
| 500 | 500 | $1.25 |

A link that points to a deleted or hidden video returns `not_found`, which is charged like any call; a malformed link returns `invalid_params`, which is free. If your loop may retry, send an `Idempotency-Key` per link; a repeat within 24 hours replays the stored answer for free.

## Keep the ID as text

TikTok video IDs are 19 digits. JavaScript numbers lose precision past 16 digits, and Excel shows them in scientific notation and drops the end. Store them as strings everywhere, and the ID you saved today will still work with [TikTok video comments](/apis/tiktok/videos/comments/list/) next month.

## When you do not need this

- If you only need the ID and your redirect-following works where you run it, that costs nothing. Keep it, and fall back to the API when it fails.
- TikTok's public oEmbed endpoint returns embed HTML, title, author and thumbnail for a video URL, which is enough to show a preview, though not stats.
- For a handful of links, opening each in a browser and copying the address bar is fine.

Every error code, and which ones are worth a retry, is on [errors](/docs/errors/). To keep tracking the same videos over time, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [How fresh is the data from a social media API?](https://okdata.online/answers/how-fresh-is-social-media-api-data/)
- [How do I track clip views on TikTok, YouTube Shorts, Instagram Reels and X to pay clippers per 1,000 views?](https://okdata.online/answers/clipper-payout-view-tracking/)
- [How do I export all the comments on a TikTok video to CSV or Excel?](https://okdata.online/answers/export-tiktok-comments-csv/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post detail API](https://okdata.online/roles/posts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/62634579

Updated 2026-11-12
