Canonical page: https://okdata.online/answers/weibo-keyword-monitoring/

# How do I monitor Weibo for new posts mentioning my brand?

> Watch Weibo for new posts that mention your brand: keyword search sorted by latest, keep only posts you have not seen, stop paging early. Daily cost and code.

**Short answer: **Run okdata's Weibo post search with sort=latest for each brand keyword every hour, and stop paging as soon as you reach a post you already stored. A page holds about 10 posts and costs $0.0025, so 3 keywords checked hourly at 2 pages each (144 calls) cost $0.36 a day.

Say you run social for a skincare brand. You want every new Weibo post that names the brand or its two best-selling products in one sheet each morning, with reposts and likes, so the team can thank fans, answer complaints and spot a problem early. That is a keyword search sorted by newest first, run on a schedule, that remembers what it has already seen.

## The endpoint

[Weibo post search](/apis/weibo/posts/search/) takes `query` and `sort`. With `sort=latest` you get the newest matching posts first, about 10 per page, each with text, time, author (ID, name, followers, verified), likes, comments, reposts, images and hashtags. Pass `page.next_cursor` back as `cursor` for the next page; each page is billed on its own.

## What a day costs

| Brand volume | Pages per keyword per hour | Calls a day (3 keywords) | Cost a day |
|---|---|---|---|
| Quiet | 1 | 72 | $0.18 |
| Typical | 2 | 144 | $0.36 |
| Busy launch week | 5 | 360 | $0.90 |

Most hours you stop after the first page, because the second page is already old news. The early stop is where the savings come from.

## The monitor

```python
import json, os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["山野护肤", "山野精华", "山野防晒"]
MAX_PAGES = 5

seen = set(open("seen.txt").read().split()) if os.path.exists("seen.txt") else set()
new = []
for kw in KEYWORDS:
    cursor = None
    for _ in range(MAX_PAGES):
        params = {"query": kw, "sort": "latest", **({"cursor": cursor} if cursor else {})}
        r = requests.get(URL, headers=H, params=params, timeout=30).json()
        if r["code"] != "ok":
            print(kw, r["code"], r["message"]); break
        fresh = [p for p in r["data"]["items"] if p["id"] not in seen]
        new += fresh
        seen.update(p["id"] for p in fresh)
        if len(fresh) < len(r["data"]["items"]) or not r["page"]["has_more"]:
            break  # reached posts we already have
        cursor = r["page"]["next_cursor"]

with open("mentions.jsonl", "a", encoding="utf-8") as f:
    for p in new:
        f.write(json.dumps(p, ensure_ascii=False) + "\n")
open("seen.txt", "w").write("\n".join(seen))
```

## Limits worth knowing

- Search returns what Weibo's search chooses to show. Posts from restricted accounts, or posts Weibo hides from search, never appear, so treat this as a strong sample, not a complete record.
- Short brand names match inside unrelated words in Chinese. Add a product word to the query, or filter the results before anyone reads them.
- Long posts can come back cut short; with `view=full`, `ext.is_long_text` marks them. For the rest, look the post up in [Weibo post detail](/apis/weibo/posts/get/), $0.0025 a post.
- The replies under a complaint come from [Weibo post comments](/apis/weibo/posts/comments/list/), hottest first, $0.0025 a page. One account's own posts come from [Weibo account posts](/apis/weibo/users/posts/list/).

## Other ways

Social listening platforms bundle this with sentiment dashboards and suit teams that want reports, not scripts. For a one-off deep crawl that includes comments, an open-source crawler such as MediaCrawler run with your own Weibo login does more, at the cost of maintaining the cookie. Under ten mentions a day, the Real-time tab of Weibo search read by hand is enough. More on the whole workflow: [word of mouth](/solutions/word-of-mouth/).

## Endpoints used

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Weibo post detail](https://okdata.online/apis/weibo/posts/get/) `weibo.posts.get`: $0.0025 per call
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) `weibo.posts.comments.list`: $0.0025 per call · about 20 comments per page
- [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/) `weibo.users.posts.list`: $0.0025 per call · about 20 posts per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How can I search Weibo posts by keyword without a login cookie?](https://okdata.online/answers/weibo-search-without-cookie/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [How do I find Weibo bloggers (KOLs) in a niche?](https://okdata.online/answers/weibo-find-kols-in-niche/)
- [How do I get alerted when my brand or a keyword hits Weibo hot search?](https://okdata.online/answers/weibo-hot-search-brand-alert/)
- [How do I export Weibo search results to Excel?](https://okdata.online/answers/weibo-search-export-excel/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/dataabc/weibo-crawler/issues/603

Updated 2026-12-12
