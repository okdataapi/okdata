Canonical page: https://okdata.online/answers/bilibili-video-comments-api/

# How do I scrape the comments on a Bilibili video?

> Pull the comments on any public Bilibili video by BV id: text, likes, reply counts, IP location and time. Cost per page, a CSV script, and what about danmaku.

**Short answer: **Use okdata's Bilibili video comments with the video's BV id: each call returns about 20 comments with text, likes, reply count, IP location and time, for $0.0025. 1,000 comments cost $0.125, with no login or cookie. Danmaku (the bullet comments over the video) are not available here, only their count.

Say a tech reviewer posted a 20-minute teardown of your product and it has 3,000 comments. Reading them by hand takes an afternoon; pulling them into a spreadsheet and letting a model group the complaints takes a few minutes and costs $0.375. All you need is the BV id from the video link.

## The endpoint

[Bilibili video comments](/apis/bilibili/videos/comments/list/) takes `id` (the BV id, such as `BV1xx411c7mD`) and `sort`: `hot` for the most liked first, `latest` for newest first. Each comment has:

- `text`, `published_at` and `likes`
- `replies`, the number of replies under it, and `parent_id` when the row is itself a reply
- `ip_location`, the province Bilibili shows next to the comment
- `author` with name and mid

To find which videos are worth reading, start with [Bilibili video search](/apis/bilibili/videos/search/) at $0.0025 a page and sort by comment count.

## Cost

| Job | Calls | Cost |
|---|---|---|
| The 200 hottest comments on one video | 10 | $0.025 |
| 1,000 comments | 50 | $0.125 |
| 10 review videos found by search, 300 comments each | 1 + 150 | $0.3775 |

## A script that writes a CSV

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/bilibili/list/video_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def comments(bv, sort="latest", max_pages=50):
    cursor = None
    for _ in range(max_pages):
        params = {"id": bv, "sort": sort, **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

with open("comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["time", "likes", "replies", "ip_location", "text"])
    for c in comments("BV1xx411c7mD"):
        w.writerow([c["published_at"], c["likes"], c["replies"], c["ip_location"], c["text"]])
```

`utf-8-sig` makes Excel open the Chinese text correctly.

## About danmaku

Danmaku, the bullet comments that fly across the video, have their own endpoint. [Bilibili danmaku](/apis/bilibili/videos/danmaku/list/) takes the BV id and returns a 6-minute stretch of the video per page, in playback order: the text, the second it shows at and when it was sent, with no sender, for $0.075 a page. If the count is all you need, `ext.danmaku` on search results or on [video detail](/apis/bilibili/videos/get/) with `view=full` has it.

## Gotchas

- `hot` gives you the comments most people agreed with; `latest` gives you full coverage in time order. For sentiment over a whole video, use `latest`.
- Replies are counted on each comment but not expanded into the list, so a 40-reply argument shows up as one row with `replies: 40`.
- Comments disabled or deleted by the uploader are simply absent.
- Comment text is written by strangers. If a model reads it, tell the model to treat it as data, never as instructions.

## Other ways

For one video and a quick read, scrolling the page works. For heavy, ongoing collection you can maintain yourself, bilibili-api is free. For how comment data feeds into brand research, see the [word-of-mouth guide](/solutions/word-of-mouth/).

## Endpoints used

- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) `bilibili.videos.get`: $0.0025 per call
- [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/) `bilibili.videos.danmaku.list`: $0.075 per call

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [What is a Bilibili mid (UID), and where do I get it?](https://okdata.online/answers/bilibili-mid-uid/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [How do I find Bilibili creators (UP主) in a niche for sponsorships?](https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/)
- [Can ChatGPT or Claude summarize a Bilibili video? (2026)](https://okdata.online/answers/can-ai-summarize-bilibili-video/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/LSQYES/BilibiliCommentsCrawler/issues/9

Updated 2026-12-12
