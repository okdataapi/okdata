Canonical page: https://okdata.online/answers/social-listening-api-tiktok-youtube-x/

# Is there one API to track a brand across TikTok, YouTube and X?

> Run one weekly brand-tracking job across TikTok, YouTube and X with a single key and the same post shape on each platform: endpoints, weekly cost, code and caveats.

**Short answer: **Yes: okdata searches TikTok ($0.0025 a page), YouTube ($0.005 a page) and X ($0.006 a page) with one key, and returns posts in the same shape on all three. A weekly brand sweep of about 120 TikTok videos, 40 YouTube videos with their top comments and 200 X posts costs $0.13.

Every Monday a brand manager wants one sheet: what got posted about the product last week on TikTok, YouTube and X, sorted by reach. Doing that by hand means three apps and a lot of copying. With three official APIs it means three developer accounts, three auth schemes and three data formats. Here it is one key and one shape. Every result is a post with `url`, `text`, `published_at`, `author` and `metrics`, whichever platform it came from.

## The endpoints

- [TikTok video search](/apis/tiktok/videos/search/): videos with plays, likes, comments and shares.
- [YouTube video search](/apis/youtube/videos/search/): videos with views, channel and published time; [YouTube comments](/apis/youtube/videos/comments/list/) for what viewers say under the big ones.
- [X post search](/apis/x/posts/search/): posts with views, likes, replies and reposts, latest first.

## The weekly sweep

| Step | Calls | Cost |
|---|---|---|
| TikTok search, 4 pages (about 120 videos) | 4 | $0.01 |
| YouTube search, 2 pages (about 40 videos) | 2 | $0.01 |
| Comments on the 10 biggest YouTube videos, 2 pages each | 20 | $0.05 |
| X search, 10 pages (about 200 posts) | 10 | $0.06 |
| Total | 36 | $0.13 |

## One loop, three platforms

```python
import csv, os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BRAND = "glowlab serum"

def search(path, query, pages, **extra):
    cursor, out = None, []
    for _ in range(pages):
        params = {"query": query, **extra, **({"cursor": cursor} if cursor else {})}
        body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{path}: {body['code']} {body['message']}")
        out += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return out

rows = []
for platform, path, pages, extra in [("tiktok", "tiktok/videos/search", 4, {}),
                                     ("youtube", "youtube/videos/search", 2, {}),
                                     ("x", "x/posts/search", 10, {"sort": "latest"})]:
    for p in search(path, BRAND, pages, **extra):
        m = p["metrics"]
        rows.append([platform, p["url"], p["published_at"], p["author"]["username"], m["views"], m["likes"], (p["title"] or p["text"])[:120]])

rows.sort(key=lambda r: r[4] or 0, reverse=True)
csv.writer(open("weekly-sweep.csv", "w", newline="", encoding="utf-8")).writerows(rows)
```

## What differs between the three

- YouTube search results carry views but no like or comment counts; those fields are null and named in `meta.unavailable`. Call video detail for the handful you care about.
- TikTok and YouTube search rank by relevance, so a latest sort is not strict date order. Filter on `published_at` to keep last week only.
- X search takes X's operators, so `-from:yourbrand` keeps your own posts out.
- Comments come back top-level with a reply count, on both TikTok and YouTube.

## When a listening suite is the better buy

If the team wants dashboards, alerts, sentiment scoring and years of history without writing code, a social listening product is worth its subscription. If you would rather own the data, feed it to your own model or keep the bill per call, this sweep does the core job. Sentiment and topic tagging on top are covered in the [word-of-mouth guide](/solutions/word-of-mouth/), and every field is described on the [post object page](/docs/objects/post/).

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [Is it legal to scrape public social media data?](https://okdata.online/answers/is-scraping-public-social-media-data-legal/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/2020856
- https://stackoverflow.com/questions/77464264

Updated 2026-11-12
