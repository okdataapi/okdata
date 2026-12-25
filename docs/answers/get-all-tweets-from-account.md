Canonical page: https://okdata.online/answers/get-all-tweets-from-account/

# How do I get all the tweets from a Twitter account?

> Collect an X (Twitter) account's posts: page its timeline newest first, then reach older periods with from: and date-sliced search. Costs, code and limits.

**Short answer: **Page the account with okdata's X account posts ($0.0025 per page of about 20 posts, newest first), and reach older periods with X post search using from:handle plus since:/until: dates ($0.006 per page). A year of an account that posts ten times a day is about 183 pages, roughly $0.4575.

Say you want everything a competitor posted on X this year, to see what they announced and what landed. Two calls cover it. [X account posts](/apis/x/users/posts/list/) gives the account's posts newest first, a page at a time, and you stop when you pass your start date. For older stretches, or to be sure nothing was skipped, [X post search](/apis/x/posts/search/) with `from:handle` and a date window goes back period by period.

## Plan the run

Check the profile first with [X account profile](/apis/x/users/get/) ($0.0025). Its `posts` field is X's own total for the account. That total includes replies and reposts, so your collected count will rarely match it exactly, but it tells you whether you are dealing with 400 posts or 40,000.

| Account | Posts | Pages | Cost |
|---|---|---|---|
| Posts 2 a day, one year | about 730 | 37 | $0.0925 |
| Posts 10 a day, one year | about 3,650 | 183 | $0.4575 |
| Same, sliced by month through search | about 3,650 | 183 | $1.098 |

## Code: timeline until a cut-off date

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
START = "2026-01-01"

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

posts, cursor = [], None
while True:
    body = get("x/users/posts/list", username="openai", **({"cursor": cursor} if cursor else {}))
    batch = body["data"]["items"]
    posts += [p for p in batch if p["published_at"] >= START]
    if not body["page"]["has_more"] or (batch and batch[-1]["published_at"] < START):
        break
    cursor = body["page"]["next_cursor"]

print(len(posts), "posts since", START)
```

For the search route, loop over months with `query=f"from:openai since:{a} until:{b}"` and `sort=latest`. Add `-filter:replies` if you only want the account's own posts and not its replies to others.

## Limits

- How deep the timeline pages go is up to X. If it stops before your start date, switch to the monthly search slices.
- Protected accounts and deleted posts cannot be collected.
- Each page is one charge, a page that fails at the platform included.

## The official alternative

X's API returns at most the 3,200 most recent posts from a user's timeline. Its full-archive search with `from:` goes back to 2006 for pay-per-use accounts, at $0.005 per post. For one account with a few thousand posts that is a fair price, and it is the route to pick if you need X's own guarantee of completeness. For a dozen competitor accounts every week, per-page billing adds up to less. The [competitor monitoring guide](/solutions/competitor-monitoring/) shows a weekly version of this run.

## Endpoints used

- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.users.posts.list`: $0.0025 per call · about 20 posts per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/) `x.users.get`: $0.0025 per account · at most $0.25 per call

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [snscrape fails on Twitter with blocked (404). Is there a working replacement?](https://okdata.online/answers/snscrape-twitter-blocked-404/)
- [twscrape says No active accounts and my X accounts keep getting locked. What now?](https://okdata.online/answers/twscrape-no-active-accounts/)
- [Twitter's free academic API is gone. How can researchers collect tweets now?](https://okdata.online/answers/twitter-academic-api-alternative/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post search API](https://okdata.online/roles/posts-search/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/6083982
- https://stackoverflow.com/questions/29018875

Updated 2026-11-12
