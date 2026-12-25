Canonical page: https://okdata.online/answers/x-trends-by-country-api/

# How do I get Twitter trending topics for a specific country through an API?

> Get X (Twitter) trends for one country by ISO code, no WOEID lookup: supported countries, what each row holds, the cost of hourly snapshots, and a Python job.

**Short answer: **Call okdata's X trending topics with an ISO country code, for example country=ID for Indonesia, or leave it out for worldwide. One call returns the current board of about 30 trends with rank and name for $0.012, so a daily snapshot for a year costs $4.38.

A social team in Jakarta wants Indonesia's X trends in their channel at 8 every morning, so they can jump on a topic before lunch. [X trending topics](/apis/x/trends/list/) takes `country=ID` and returns the board as X shows it for that country: rank, the trend's name, its post volume when X displays one, and a search link. No WOEID lookup, no X developer account.

## Countries

Pass a two-letter ISO code: US, GB, CA, AU, IN, JP, KR, ID, PH, MY, SG, AE, SA, TR, RU, DE, FR, ES, IT, NL, BR, MX or AR. Leave `country` out for worldwide trends. Any other code is answered with `invalid_params`, which is not charged, and its `problems` line lists the codes that work. City-level trends are not offered.

## Cost of a schedule

| Schedule | Calls | Cost |
|---|---|---|
| One country, once a day for a year | 365 | $4.38 |
| One country, every hour for 30 days | 720 | $8.64 |
| Five countries, daily for 30 days | 150 | $1.80 |

## A morning job

```python
import csv, datetime, os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def trends(country):
    body = requests.get(f"{API}/x/trends/list", headers=H, params={"country": country}, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

today = datetime.date.today().isoformat()
with open("x-trends.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for country in ["ID", "MY", "PH"]:
        for t in trends(country):
            w.writerow([today, country, t["rank"], t["name"], t["heat"], t["url"]])
```

Run it from cron. The file becomes a dated archive you can chart later, which X itself does not keep for you.

## Find out what a trend is about

A trend name alone is often cryptic. Pass it to [X post search](/apis/x/posts/search/) with `sort=top` and read the first page ($0.006) to see the posts driving it.

## Gotchas

- `heat` is null when X shows no post count for a trend.
- The board is a snapshot. Trends can come and go within an hour, so store what you saw with the time.
- These are the public country trends. The personalised For you list is not available.

## The official route

X's API serves trends by WOEID, a Yahoo place ID (Indonesia is 23424846), and charges $0.010 per trends request under pay-per-use. If you already hold an X developer account and need just one country, that is a fine option. For several countries on a schedule without a developer account, the ISO code is simpler. The [trend research guide](/solutions/trend-research/) combines trends with search into one workflow.

## Endpoints used

- [X trending topics](https://okdata.online/apis/x/trends/list/) `x.trends.list`: $0.012 per call · about 30 board entries per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [How do I give my AI agent live X (Twitter) search without the official X API?](https://okdata.online/answers/ai-agent-live-x-search/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [X trending topics: today’s list](https://okdata.online/tools/hot-search/x/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/4397815
- https://stackoverflow.com/questions/65011140

Updated 2026-11-12
