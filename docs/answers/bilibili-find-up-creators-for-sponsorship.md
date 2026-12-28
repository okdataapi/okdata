Canonical page: https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/

# How do I find Bilibili creators (UP主) in a niche for sponsorships?

> Build a shortlist of Bilibili creators in a niche from search results: group videos by uploader, rank by typical views and recency. Cost, script and limits.

**Short answer: **Search Bilibili for your niche's keywords with okdata, collect a few hundred videos, group them by uploader and rank uploaders by their typical views and how recently they posted. Ten pages for each of five keywords is $0.125 at $0.0025 a page. Search results leave follower counts empty, so add them for the shortlist with account profile at $0.0025 a creator, or read rate cards and audience from Huahuo, Bilibili's sponsorship marketplace, at $0.016 a creator.

A mechanical keyboard brand wants ten mid-sized tech creators for a launch: big enough to move sales, small enough to answer a DM and fit the budget. The fastest honest way to a shortlist is to let the content point to the creators. Search the topics your buyers watch, see who keeps showing up with videos that get watched, and only then look at the people.

## The method

1. **Search the niche.** Run [Bilibili video search](/apis/bilibili/videos/search/) for five to ten keywords your buyers would type (客制化键盘, 键盘测评, 轴体推荐...). Use `sort=most_viewed` to see who wins the topic and `sort=latest` to see who is active now.
2. **Group by uploader.** Every result has `author.id` (the creator's mid) and `author.name`. Count each creator's videos in your results and take the median views.
3. **Rank.** Favour creators with several videos in the niche, a steady median rather than one viral hit, and a recent `published_at`.
4. **Check engagement.** For the top 30 videos, [Bilibili video detail](/apis/bilibili/videos/get/) with `view=full` adds coins and danmaku count. A video with many views but very few coins or comments deserves a second look.

## Cost

| Step | Calls | Cost |
|---|---|---|
| 5 keywords × 10 pages | 50 | $0.125 |
| Same, both sorts | 100 | $0.25 |
| Plus detail on 30 top videos | 100 + 30 | $0.325 |

## Script

```python
import os, statistics, collections, requests

URL = "https://api.okdata.online/v1/bilibili/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["客制化键盘", "键盘测评", "轴体推荐"]

by_up = collections.defaultdict(list)
for kw in KEYWORDS:
    for sort in ("most_viewed", "latest"):
        cursor = None
        for _ in range(5):
            params = {"query": kw, "sort": sort, **({"cursor": cursor} if cursor else {})}
            body = requests.get(URL, headers=H, params=params, timeout=60).json()
            if body["code"] != "ok":
                break
            for v in body["data"]["items"]:
                by_up[(v["author"]["id"], v["author"]["name"])].append(v)
            if not body["page"]["has_more"]:
                break
            cursor = body["page"]["next_cursor"]

rows = []
for (mid, name), vids in by_up.items():
    unique = {v["id"]: v for v in vids}.values()
    views = [v["metrics"]["views"] or 0 for v in unique]
    rows.append((len(views), statistics.median(views), max(v["published_at"] for v in unique), name, mid))

for n, med, last, name, mid in sorted(rows, reverse=True)[:30]:
    print(f"{name}  videos={n}  median_views={med:,.0f}  last={last[:10]}  https://space.bilibili.com/{mid}")
```

## What search alone cannot tell you

- Search results leave `author.followers` null, and `meta.unavailable` says so. Add followers, video count and total likes for the shortlist with [account profile](/apis/bilibili/users/get/), $0.0025 a creator.
- You only see the videos that matched your keywords, which is a sample of each creator's work. To see everything a shortlisted creator posted lately, page through [their videos](/apis/bilibili/users/videos/list/) at $0.0025 for about 30 videos.
- Views in search results are lifetime totals. A two-year-old video will look stronger than last week's; compare creators on recent videos.

## The official route

Bilibili's own creator marketplace, 花火 (huahuo.bilibili.com), shows verified follower counts, audience profiles and quoted prices, and brand deals on Bilibili are expected to go through it anyway. The API reads it as well: [Huahuo creator search](/apis/bilibili/huahuo/creators/search/) finds creators by keyword with their rate cards in yuan, and [Huahuo creator profile](/apis/bilibili/huahuo/creators/get/) adds average views and the audience split for $0.016 a creator. The search method above still finds the creators Huahuo does not list. For a run with real rate cards, see [Bilibili data in English](/answers/bilibili-data-outside-china-english/); for typical list prices by section, see [Bilibili creator rates by section](/answers/bilibili-creator-rates-2026/). Agencies and MCNs can also hand you a list, at a fee. For the same workflow on Douyin, Xiaohongshu and TikTok, see the [creator discovery guide](/solutions/creator-discovery/).

## Endpoints used

- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) `bilibili.videos.get`: $0.0025 per call
- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) `bilibili.users.get`: $0.0025 per call
- [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`: $0.0025 per call · about 30 videos per page
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`: $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`: $0.016 per call

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [How can I tell whether a Bilibili creator's audience is really engaged, beyond views and likes?](https://okdata.online/answers/bilibili-coins-vs-likes-engagement/)
- [How much do Bilibili creators charge? Huahuo rate cards in 7 categories (December 2026)](https://okdata.online/answers/bilibili-creator-rates-2026/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [How do I scrape the comments on a Bilibili video?](https://okdata.online/answers/bilibili-video-comments-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.woshipm.com/it/5814972.html

Updated 2026-12-12
