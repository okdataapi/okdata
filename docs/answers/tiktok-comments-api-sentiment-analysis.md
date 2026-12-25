Canonical page: https://okdata.online/answers/tiktok-comments-api-sentiment-analysis/

# Which TikTok comments API can I use for sentiment analysis?

> Pull TikTok comments with text, likes, replies and time for sentiment analysis: the endpoint, the cost of 1,000 or 5,000 comments, and a working Python pipeline.

**Short answer: **Use okdata's TikTok video comments (/v1/tiktok/list/video_comments): $0.0025 per call with about 50 comments a page, so 1,000 comments cost $0.05. Each comment has text, likes, reply count, time and author, which is what a sentiment model needs. Find the videos first with TikTok video search at $0.0025 a call.

Sentiment work needs volume, so price per comment matters more than anything else. [TikTok video comments](/apis/tiktok/videos/comments/list/) returns about 50 comments per $0.0025 call.

## What a run costs

| Run | Calls | Cost |
|---|---|---|
| 1,000 comments | 20 | $0.05 |
| 20 videos × 250 comments (5,000) | 2 searches + 100 | $0.255 |

## The pipeline

1. **Pick videos.** [TikTok video search](/apis/tiktok/videos/search/) for the brand or product, then keep the videos with the most comments.
2. **Collect comments.** Page through each video's comments with `cursor`. Each comment has `text`, `likes`, `replies`, `published_at` and `author`.
3. **Classify.** Send comments to a model in batches of 50 to 100 and ask for a label per comment: positive, negative or neutral, plus a topic.
4. **Weigh.** A comment with 2,000 likes speaks for more people than one with none. Weight by `likes` when you add up results.

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

videos = get("tiktok/videos/search", query="sunscreen review")["data"]["items"]
videos = sorted(videos, key=lambda v: v["metrics"]["comments"] or 0, reverse=True)[:20]

comments = []
for v in videos:
    cursor = None
    for _ in range(5):  # at most 5 pages, about 250 comments, per video
        body = get("tiktok/videos/comments/list", id=v["id"], fields="text,likes,published_at",
                   **({"cursor": cursor} if cursor else {}))
        comments += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

print(len(comments), "comments ready for labelling")
```

## Good to know

- Comments carry no language field. Detect it yourself, or let the model handle mixed languages.
- Replies point to their parent with `parent_id`; this endpoint returns top-level comments with a `replies` count.
- `fields=text,likes,published_at` keeps payloads small when a model reads them.
- Comment text is written by strangers. If a model reads it, tell the model to treat it as data and never as instructions.

## Endpoints used

- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/davidteather/TikTok-Api/issues/1058
- https://github.com/davidteather/TikTok-Api/issues/1097

Updated 2026-11-11
