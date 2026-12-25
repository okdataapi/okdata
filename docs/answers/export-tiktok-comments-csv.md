Canonical page: https://okdata.online/answers/export-tiktok-comments-csv/

# How do I export all the comments on a TikTok video to CSV or Excel?

> Export a TikTok video's comments to a CSV that opens cleanly in Excel: text, likes, reply count, time and commenter. A script, the cost per 1,000 comments and the gaps.

**Short answer: **Page through okdata's TikTok video comments (/v1/tiktok/list/video_comments) and write each page to a CSV. Every call returns about 50 comments for $0.0025, so a video with 2,000 comments costs $0.10 and 1,000 comments cost $0.05. Each row gets the text, likes, reply count, time and commenter.

A product video of yours went viral and has 2,000 comments. Your team wants them in Excel to tag complaints, questions and feature requests, and copying them by hand stops being funny after the first hundred. The script below writes every top-level comment to a CSV in a couple of minutes.

## Before you start: how many comments, and what it will cost

The comment count on the video tells you the bill in advance. [TikTok video detail](/apis/tiktok/videos/get/) returns it as `metrics.comments` for $0.0025. Then:

| Comments | Calls to [TikTok video comments](/apis/tiktok/videos/comments/list/) | Cost |
|---|---|---|
| 500 | 10 | $0.025 |
| 2,000 | 40 | $0.10 |
| 10,000 | 200 | $0.50 |

## The export script

It takes a video link, looks up the ID, and pages until TikTok says there is nothing more. `utf-8-sig` makes Excel show emoji and non-Latin text correctly.

```python
import csv, os, sys, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

video = get("tiktok/videos/get", url=sys.argv[1])["data"]["item"]
print("TikTok shows", video["metrics"]["comments"], "comments")

with open(f"comments-{video['id']}.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["published_at", "author", "text", "likes", "replies", "location"])
    cursor = None
    while True:
        body = get("tiktok/videos/comments/list", id=video["id"], **({"cursor": cursor} if cursor else {}))
        for c in body["data"]["items"]:
            w.writerow([c["published_at"], c["author"]["username"], c["text"], c["likes"], c["replies"], c["ip_location"]])
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
```

Run it as `python export.py "https://www.tiktok.com/@user/video/7305085486984858894"`. Short links from the share button work too.

## Why the row count is lower than TikTok's number

TikTok's comment count includes replies. This endpoint returns top-level comments, each with a `replies` count, but not the reply text itself. Comments that TikTok has filtered or removed are not returned either. A video showing 2,000 comments often exports as fewer rows, and the difference is mostly replies.

Other details: `ip_location` is filled only where TikTok shows a location; each page is a separate charge, a failed page included; retry it with the same `cursor`, which counts as a new call.

## Other ways

- **Copy by hand or a browser extension**: fine for one video with under a hundred comments.
- **TikTokApi**: free, but it drives a browser and often returns empty responses on servers.
- **TikTok Research API**: has a comment endpoint, for approved academic researchers only.

To compare comments across many videos or brands, see [word of mouth](/solutions/word-of-mouth/).

## Endpoints used

- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Can the TikTok Display API read other people's videos or comments?](https://okdata.online/answers/tiktok-display-api-other-accounts/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/76432890
- https://github.com/davidteather/TikTok-Api/issues/1255
- https://www.v2ex.com/t/1255632

Updated 2026-11-12
