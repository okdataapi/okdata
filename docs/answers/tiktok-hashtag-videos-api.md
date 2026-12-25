Canonical page: https://okdata.online/answers/tiktok-hashtag-videos-api/

# How do I get the videos for a TikTok hashtag through an API?

> No TikTok hashtag feed here, so search the tag as a keyword and keep the videos that carry it. How well that works, what it costs, and when to use something else.

**Short answer: **There is no hashtag feed in the catalog, so search the tag as a keyword with okdata's TikTok video search (/v1/tiktok/search/videos) and keep the videos whose hashtags list contains it. Each page of about 30 videos costs $0.0025; 300 videos take 10 calls, $0.025.

A café chain launched #matchamonday and wants to see what people posted with it: who joined, which videos got liked, what they said in the captions. On TikTok you open the hashtag page and scroll. Through an API you cannot fetch that page directly, at least not here. What you can do is search for the tag and filter. For most campaign checks that gets you the videos that matter, the ones TikTok ranks highest.

## How to do it

1. Search the tag text with [TikTok video search](/apis/tiktok/videos/search/), as plain words: `matchamonday` or `matcha monday`.
2. Each video comes back with a `hashtags` list. Keep only the videos whose list contains the tag, compared in lowercase.
3. Page with `page.next_cursor` until you stop finding new matches.
4. Use `sort=most_liked` to see the top of the tag first.

```python
import os, requests

URL = "https://api.okdata.online/v1/tiktok/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
TAG = "matchamonday"

found, cursor = {}, None
for _ in range(10):  # at most 10 pages, about 300 videos
    params = {"query": TAG, "sort": "most_liked", **({"cursor": cursor} if cursor else {})}
    body = requests.get(URL, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    for v in body["data"]["items"]:
        if TAG in [h.lower() for h in (v["hashtags"] or [])]:
            found[v["id"]] = (v["author"]["username"], v["metrics"]["likes"], v["url"])
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

print(len(found), "videos carry", "#" + TAG)
```

## Cost

| Depth | Calls | Cost |
|---|---|---|
| First page | 1 | $0.0025 |
| About 300 videos | 10 | $0.025 |
| 1,000 videos | 34 | $0.085 |

You pay for every page you fetch, including the videos the filter throws away. A distinctive tag wastes little; a generic one like #fyp wastes most of each page.

## Where this falls short

- You get what search returns for the words, ranked by relevance or likes. That overlaps with the hashtag page but is not the same list, and it is not every video ever tagged.
- The tag's total view count shown on its TikTok page is not returned.
- There is no date filter; sort on `published_at` to see the newest posts.
- For a big, long-running tag, you will see the head of it, not the long tail.

## When to use something else

- **TikTok's Research API** can query by hashtag name with a date range, and it is free for approved non-profit academic researchers.
- **TikTok Creative Center** shows which hashtags are trending by region for advertisers, without code.
- **TikTokApi's hashtag feature** exists, though its issue tracker is full of reports that it stops returning results.

For tracking what rises and falls over weeks, see [trend research](/solutions/trend-research/).

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post search API](https://okdata.online/roles/posts-search/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/davidteather/TikTok-Api/issues/1222
- https://github.com/davidteather/TikTok-Api/issues/1248
- https://github.com/davidteather/TikTok-Api/issues/1175

Updated 2026-11-12
