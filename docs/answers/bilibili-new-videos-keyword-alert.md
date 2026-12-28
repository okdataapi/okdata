Canonical page: https://okdata.online/answers/bilibili-new-videos-keyword-alert/

# How do I get notified when new Bilibili videos mention my product?

> Watch Bilibili for new videos that mention your brand or product: search by newest on a schedule, alert only on unseen BV ids. Monthly cost and a script.

**Short answer: **Run okdata's Bilibili video search with sort=latest every hour or two, keep the BV ids you have already seen, and send yourself only the new ones. Each check is one call at $0.0025 covering about 20 newest videos, so one keyword checked every two hours costs $0.90 a month.

You make a note-taking app, and a mid-sized creator just posted a review that calls your sync feature broken. You want to know the same afternoon, while the comment section is still forming and a reply from your team can change the tone. A small job that searches Bilibili for your product name, newest first, every couple of hours, and pings you about anything new, gets you there.

## How it works

[Bilibili video search](/apis/bilibili/videos/search/) with `sort=latest` returns the newest videos matching your keyword, about 20 per page. Keep a list of BV ids you have already seen. On each run, anything not on the list is new: send it to your chat or inbox, then add it to the list. If every result on the first page is new, fetch the next page too; otherwise stop.

When an alert fires, [Bilibili video comments](/apis/bilibili/videos/comments/list/) shows what viewers are saying, at $0.0025 per page.

## Monthly cost

| Setup | Calls a month | Cost |
|---|---|---|
| 1 keyword, every 2 hours | 360 | $0.90 |
| 3 keywords, hourly | 2,160 | $5.40 |
| 3 keywords hourly, plus first comment page on 30 new videos | 2,160 + 30 | $5.475 |

## The watcher

```python
import json, os, pathlib, requests

URL = "https://api.okdata.online/v1/bilibili/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["你的产品名", "your product"]
SEEN = pathlib.Path("seen.json")

seen = set(json.loads(SEEN.read_text())) if SEEN.exists() else set()
new = []
for kw in KEYWORDS:
    cursor = None
    for _ in range(3):  # at most 3 pages per keyword per run
        params = {"query": kw, "sort": "latest", **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            print(kw, body["code"])
            break
        fresh = [v for v in body["data"]["items"] if v["id"] not in seen]
        new += fresh
        seen.update(v["id"] for v in fresh)
        if len(fresh) < len(body["data"]["items"]) or not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

for v in new:
    print(f"{v['author']['name']}: {v['title']} ({v['metrics']['views']} views) {v['url']}")
SEEN.write_text(json.dumps(sorted(seen)))
```

Swap the `print` for a webhook call to Feishu, Slack or email. On the first run, every result is new; run it once without alerts to fill `seen.json`.

## Gotchas

- New uploads take a while to appear in Bilibili's own search, so alerts trail the upload by minutes to hours.
- Search matches titles, tags and descriptions. A creator who only says your name out loud in the video will not be found.
- Short or generic product names bring noise. Add a second word, or filter on the title before alerting.
- Only public videos show up.

## Other ways

For a single keyword, saving a Bilibili search sorted by newest and checking it each morning costs nothing. RSSHub, the open-source feed generator, has Bilibili search routes you can host yourself and feed into any RSS reader. When you want mentions across Bilibili, Weibo and Douyin in one place, the [word-of-mouth guide](/solutions/word-of-mouth/) shows the full setup.

## Endpoints used

- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [How do I scrape the comments on a Bilibili video?](https://okdata.online/answers/bilibili-video-comments-api/)
- [What is a Bilibili mid (UID), and where do I get it?](https://okdata.online/answers/bilibili-mid-uid/)
- [What rate limits does a social data API have, and how should I handle 429 errors?](https://okdata.online/answers/social-data-api-rate-limits-429/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/DIYgod/RSSHub/issues/12716
- https://vampireachao.github.io/2025/01/02/%E4%BD%BF%E7%94%A8RSSHub%E8%AE%A2%E9%98%85%E6%88%91%E7%9A%84b%E7%AB%99

Updated 2026-11-12
