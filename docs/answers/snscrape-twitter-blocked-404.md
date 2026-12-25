Canonical page: https://okdata.online/answers/snscrape-twitter-blocked-404/

# snscrape fails on Twitter with blocked (404). Is there a working replacement?

> snscrape's Twitter scrapers stopped working in 2023. How to rebuild a twitter-search or twitter-user pipeline on an X API, with field mapping, costs and limits.

**Short answer: **snscrape's Twitter modules relied on logged-out access that X closed, and there is no fix in the project. Rebuild the pipeline on okdata's X post search ($0.006 per page of about 20 posts) and X account posts ($0.0025 per page). A 10,000-post research corpus costs about $3.00.

If your thesis code still calls `snscrape twitter-search`, it has probably been printing blocked (404) since 2023. The Twitter scrapers in snscrape read pages that X used to show to logged-out visitors. X stopped doing that, and the issue on GitHub has stayed open without a fix. The rest of your pipeline can survive: swap the collection step for an API that returns the same kind of records, and keep your cleaning and analysis code.

## The replacement, command by command

| snscrape | Use instead |
|---|---|
| `twitter-search "query"` | [X post search](/apis/x/posts/search/), same query syntax |
| `twitter-user handle` | [X account posts](/apis/x/users/posts/list/), newest first |
| user profile fields | [X account profile](/apis/x/users/get/) |

Your old field names map like this: `content` is `text`, `date` is `published_at`, `likeCount` is `metrics.likes`, `retweetCount` is `metrics.reposts`, `replyCount` is `metrics.comments` and `viewCount` is `metrics.views`. Quote counts sit in `ext.quotes` when you ask for `view=full`.

## Writing JSONL the way snscrape did

```python
import json, os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def pages(path, params, limit):
    cursor = None
    for _ in range(limit):
        body = requests.get(f"{API}/{path}", headers=H, timeout=60,
                            params={**params, **({"cursor": cursor} if cursor else {})}).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

query = "climate policy lang:en since:2026-10-01 until:2026-11-01"
with open("tweets.jsonl", "w", encoding="utf-8") as out:
    for post in pages("x/posts/search", {"query": query, "sort": "latest", "view": "full"}, limit=50):
        out.write(json.dumps(post, ensure_ascii=False) + "\n")
```

## Budget

| Corpus | Pages | Cost |
|---|---|---|
| 1,000 posts | 50 | $0.30 |
| 10,000 posts | 500 | $3.00 |
| 50 accounts, 5 pages each | 250 | $0.625 |

Every page is one charge, a page that fails at the platform included, so a crash halfway through costs only the pages already requested.

## Limits worth stating in your methods section

- You get what X search returns to the public for that query. It is neither a random sample nor a complete census.
- Protected accounts and deleted posts are out of reach, as they were with snscrape.
- Reply trees take one call per post: [X post replies](/apis/x/posts/replies/list/) returns about 35 replies a page, in the order X ranks them.

## Other routes

X's official full-archive search goes back to 2006 and is open to pay-per-use accounts at $0.005 per post read. It is the cleaner choice when a reviewer will ask exactly how the data was sampled. snscrape itself still covers some other sites. Whichever route you take, keep the exact queries and collection dates with the data. More on running collections like this is in the [trend research guide](/solutions/trend-research/).

## Endpoints used

- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.users.posts.list`: $0.0025 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/) `x.users.get`: $0.0025 per account · at most $0.25 per call
- [X post replies](https://okdata.online/apis/x/posts/replies/list/) `x.posts.replies.list`: $0.0035 per call · about 35 posts per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [twscrape says No active accounts and my X accounts keep getting locked. What now?](https://okdata.online/answers/twscrape-no-active-accounts/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [How do I get all the tweets from a Twitter account?](https://okdata.online/answers/get-all-tweets-from-account/)
- [Twitter's free academic API is gone. How can researchers collect tweets now?](https://okdata.online/answers/twitter-academic-api-alternative/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post search API](https://okdata.online/roles/posts-search/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/JustAnotherArchivist/snscrape/issues/996
- https://github.com/JustAnotherArchivist/snscrape/issues/1048

Updated 2026-12-12
