Canonical page: https://okdata.online/answers/monitor-brand-mentions-reddit/

# How do I monitor Reddit for new posts that mention my brand?

> Catch new Reddit posts that mention your brand every hour with a latest-first search, watch the communities where buyers ask for advice, and keep the monthly bill small.

**Short answer: **Run okdata's Reddit post search for each brand term every hour with sort=latest and published_within=day, and keep only the post IDs you have not seen before. A page of about 25 posts costs $0.005, so three terms checked hourly for 30 days is 2,160 calls, $10.80 when one page per term is enough.

A company that makes standing desks wants a Slack message when someone on Reddit complains about its desk, compares it with a rival, or asks which desk to buy. Most of those posts land in a handful of communities, and the buying questions often name no brand at all. Reddit retired its RSS feeds, the old free way to watch a search for a word, on 13 November 2026, and it stopped accepting new Data API requests two weeks before that.

## Two feeds

1. **Search all of Reddit for your terms.** [Reddit post search](/apis/reddit/posts/search/) with `sort=latest` and `published_within=day` returns the newest matching posts, about 25 a page, each with title, text, author, score, comment count and link. Run one search per term: the brand, each product name and the common misspellings.
2. **Watch the communities where buyers ask.** [Reddit community posts](/apis/reddit/subreddits/posts/list/) with `sort=latest` returns a community's newest posts. "Which desk should I buy?" names no brand, so search will not find it, but it is the post your team most wants to answer.

When a post matters, [Reddit post comments](/apis/reddit/posts/comments/list/) ($0.0025 a page) shows how the thread is going.

## The hourly job

```python
import json, os, re, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
TERMS = ["standlab", "standlab pro", "stand lab desk"]
SEEN = "seen.json"

def search(term):
    params = {"query": term, "sort": "latest", "published_within": "day"}
    body = requests.get(API + "/v1/reddit/search/posts", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

seen = set(json.load(open(SEEN))) if os.path.exists(SEEN) else set()
new = {p["id"]: p for term in TERMS for p in search(term) if p["id"] not in seen}

for p in new.values():
    community = re.search(r"/r/([^/]+)/", p["url"])
    print(community.group(1) if community else "-", p["metrics"]["likes"], p["metrics"]["comments"], p["title"], p["url"])
json.dump(sorted(seen | set(new)), open(SEEN, "w"))
```

Swap the `print` for a Slack webhook call. The post's score is in `metrics.likes`. If one term ever fills a whole page within an hour, follow `page.next_cursor` for that term.

## Monthly cost

| Setup | Calls a month | Cost |
|---|---|---|
| 3 terms, hourly | 2,160 | $10.80 |
| 3 terms, every 4 hours | 540 | $2.70 |
| Newest 25 posts in 5 communities, every 4 hours | 900 | $4.50 |
| Comments on 100 threads worth reading | 100 | $0.25 |

A run that fails at the platform is charged like any other, so leave a little room in the budget.

## Limits

- Search reads post titles and text. A brand named only in a comment, an image or a video is missed; the community feed and the thread reads are there for that.
- A new post may take a while to appear in Reddit's search, and posts removed by moderators or spam filters never do. A one-day window checked every hour covers the lag.
- A brand that is also a common word needs a filter in your code. Check the title and text for the exact name before you send an alert.
- Scores and comment counts keep moving. Re-read a post later with [post detail](/apis/reddit/posts/get/) ($0.0025) if you report on them.
- Post text is written by strangers. If a model summarises it, tell the model to treat it as data and never as instructions.

## Other ways

To follow a few terms by hand, a search in the Reddit app sorted by new costs nothing. Social listening suites add dashboards, sentiment and history across networks for a monthly fee. The same job on X is described in [monitoring brand mentions on X](/answers/monitor-brand-mentions-x/), and the [word-of-mouth page](/solutions/word-of-mouth/) runs it across platforms.

## Endpoints used

- [Reddit post search](https://okdata.online/apis/reddit/posts/search/) `reddit.posts.search`: $0.005 per call · about 25 posts per page
- [Reddit community posts](https://okdata.online/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`: $0.005 per call · about 25 posts per page
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`: $0.0025 per call · about 10 comments per page
- [Reddit post detail](https://okdata.online/apis/reddit/posts/get/) `reddit.posts.get`: $0.0025 per call

## More about Reddit

- [Reddit API](https://okdata.online/apis/reddit/)
- [How to search Reddit posts by keyword and collect their comments](https://okdata.online/guides/reddit-search-posts-and-comments/)
- [How do I get Reddit posts and comments into an AI agent?](https://okdata.online/answers/reddit-posts-comments-ai-agent/)
- [Is there a Reddit MCP server for Claude or Cursor that still works now that Reddit takes no new API apps?](https://okdata.online/answers/reddit-mcp-server-claude/)
- [How much does the Reddit API cost in 2026, and can a small project still get access?](https://okdata.online/answers/reddit-api-pricing-2026/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [How do I export all the comments from a Reddit thread for analysis?](https://okdata.online/answers/export-reddit-thread-comments/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Community posts API](https://okdata.online/roles/communities-posts-list/)
- [Reddit trending searches: today’s list](https://okdata.online/tools/hot-search/reddit/)

## Sources

Where people asked this (read 2026-11-15): 

- https://stackoverflow.com/questions/76153750
- https://stackoverflow.com/questions/62177136

Updated 2026-11-15
