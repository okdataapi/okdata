Canonical page: https://okdata.online/answers/tiktok-video-stats-by-url/

# How do I get the views, likes and shares of a TikTok video from its link?

> Turn a TikTok video link into plays, likes, comments, shares and saves with one API call, track a campaign's videos daily, and see what a month of tracking costs.

**Short answer: **Pass the link to okdata's TikTok video detail (/v1/tiktok/get/video). It reads the video ID from full links and from vm.tiktok.com short links and returns plays, likes, comments, shares and saves for $0.0025 a video. Checking 50 campaign videos every day for 30 days is 1,500 calls, $3.75.

An agency runs a creator campaign: 50 creators post, and each one sends back a link. The client wants a daily table of plays, likes and shares per video until the campaign ends. Creators do not share their analytics, and opening 50 links every morning is nobody's job. One call per link does it.

## Link in, numbers out

[TikTok video detail](/apis/tiktok/videos/get/) takes either `url` or `id`. Full links (`tiktok.com/@user/video/…`), photo posts (`/photo/…`) and the short links the app's share button makes (`vm.tiktok.com`, `vt.tiktok.com`) all work. What TikTok shows maps to these fields:

| On TikTok | Field |
|---|---|
| Plays | `metrics.views` |
| Likes | `metrics.likes` |
| Comments | `metrics.comments` |
| Shares | `metrics.shares` |
| Saves | `metrics.favorites` |

The response also carries the caption, hashtags, `published_at`, the author's handle and, with `view=full`, the video length and music under `ext`.

## What tracking costs

| Job | Calls | Cost |
|---|---|---|
| One video | 1 | $0.0025 |
| 50 videos, once | 50 | $0.125 |
| 50 videos, daily for 30 days | 1,500 | $3.75 |

## A daily snapshot script

Put the links in `links.txt`, one per line, and run this once a day. Each run appends a dated row per video to `stats.csv`.

```python
import csv, datetime, os, requests

URL = "https://api.okdata.online/v1/tiktok/get/video"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
today = datetime.date.today().isoformat()

with open("links.txt") as f, open("stats.csv", "a", newline="") as out:
    w = csv.writer(out)
    for link in filter(None, (l.strip() for l in f)):
        body = requests.get(URL, headers=H, params={"url": link}, timeout=60).json()
        if body["code"] != "ok":
            print(link, body["code"], body["message"])  # not_found and source failures are still charged
            continue
        v = body["data"]["item"]
        m = v["metrics"]
        w.writerow([today, v["id"], link, m["views"], m["likes"], m["comments"], m["shares"], m["favorites"]])
```

## Things that trip people up

- Each call is a snapshot. Growth curves come from storing the daily rows yourself.
- If TikTok hides the play count, `metrics.views` is null and `meta.unavailable` says so. Reposts are never available.
- The author's follower count is empty inside a video. Get it from [TikTok account profile](/apis/tiktok/users/get/).
- A deleted or private video returns `not_found`, which is still charged as one call. Keep video IDs as text in spreadsheets; at 19 digits, Excel rounds them.

## When something else is better

For videos on your own account, TikTok Studio's analytics are free and add watch time and audience data that public numbers lack. If creators agree to connect their accounts to your tool, TikTok's Display API gives you their stats with consent. For ten links checked once, opening them by hand is fine. For a standing watch on rivals, see [competitor monitoring](/solutions/competitor-monitoring/).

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

- https://github.com/davidteather/TikTok-Api/issues/1213
- https://github.com/davidteather/TikTok-Api/issues/1233

Updated 2026-11-12
