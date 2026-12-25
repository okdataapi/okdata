Canonical page: https://okdata.online/guides/x-trends-by-country/

# How to record X (Twitter) trends for several countries every day

> A daily job that reads the X (Twitter) trends board for ten countries and stores each snapshot in SQLite: the parameter, the code, the queries and what it costs.

One endpoint, called once per country: X trending topics with an ISO country code. The worked example reads ten countries once, 10 calls for $0.12; a country code that is not supported is refused before it reaches the platform and costs nothing, but a call that reaches the source is charged even when it comes back empty or failed.

Updated 2026-11-12

The job: a record of what trended on X, country by country, day after day. X shows the current board and nothing older, so the history only exists if you keep it. A small job that runs every morning, reads ten boards and writes them to a database gives you that history. After a month you can ask which topics trended in several countries at once, how long a topic stayed on a board, and what was trending in Japan on a given Tuesday.

You end with one SQLite table: one row per country, rank and day, with the trend's name, its post volume when X shows one, and a search link. No X developer account is involved.

## Step by step

### Step 1: read one country's board

Call [X trending topics](https://okdata.online/apis/x/trends/list/) with `country` set to a two-letter ISO code: `US`, `GB`, `JP`, `IN`, `BR` and so on. Leave `country` out for the worldwide board. Codes are not WOEIDs, the Yahoo place IDs that X's own API uses; you send the code you already know.

Not every country has a board. A code the endpoint does not support is answered with `invalid_params`, which is not charged, and its `problems` line lists the codes that work. The [trends by country answer](https://okdata.online/answers/x-trends-by-country-api/) lists them too; about two dozen large markets are covered, and city boards are not.

One call returns the whole board, about 30 trends, for $0.012. There is no second page: `page.has_more` is `false`. Each trend has:

- `rank`: its position on the board, 1 at the top.
- `name`: the trend as X shows it, a hashtag or a phrase.
- `heat`: the post volume X displays next to it, or null when X shows none.
- `url`: an X search link for the trend.

```bash
curl -G "https://api.okdata.online/v1/x/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d country=JP
```

### Step 2: the daily job with storage

The script reads each country once and appends the boards to `x_trends.db`. Each request carries an `Idempotency-Key` made of the country and the date. If cron fires twice on the same day, or you rerun the job after a crash, the second request within 24 hours returns the stored board with `meta.replayed: true` and costs nothing, so a board you already have is never paid for twice. A call that failed at the platform is a new call when you rerun it and is charged again.

```python
import datetime
import os
import sqlite3
import requests

API = "https://api.okdata.online/v1/x/list/trends"
KEY = os.environ["OKDATA_API_KEY"]
COUNTRIES = ["US", "GB", "JP", "IN", "BR", "DE", "FR", "ID", "MX", "TR"]

db = sqlite3.connect("x_trends.db")
db.execute("""CREATE TABLE IF NOT EXISTS trends (
    day TEXT, country TEXT, rank INTEGER, name TEXT, heat INTEGER, url TEXT, fetched_at TEXT,
    PRIMARY KEY (day, country, rank))""")

day = datetime.date.today().isoformat()
for country in COUNTRIES:
    headers = {"Authorization": f"Bearer {KEY}", "Idempotency-Key": f"x-trends-{country}-{day}"}
    try:
        body = requests.get(API, headers=headers, params={"country": country}, timeout=60).json()
    except requests.RequestException as err:
        print(country, "network error:", err)  # rerun later; if the answer was stored, the same key replays it free
        continue
    if body["code"] != "ok":
        print(country, body["code"], body["message"])  # still charged if it reached the platform
        continue
    rows = [(day, country, t["rank"], t["name"], t["heat"], t["url"], body["meta"]["fetched_at"])
            for t in body["data"]["items"]]
    db.executemany("INSERT OR REPLACE INTO trends VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
    db.commit()
    print(country, len(rows), "trends")
```

Schedule it with cron, for example `0 7 * * *` for 7:00 every morning. Ten countries a day for 30 days is 300 calls, $3.60. To capture faster topics, run it every few hours and change the key and the `day` column to include the hour.

### Step 3: ask the archive questions

Once a few days are stored, plain SQL answers the useful questions. Topics trending in three or more countries on the same day:

```sql
SELECT day, name, COUNT(DISTINCT country) AS countries, MIN(rank) AS best_rank
FROM trends
GROUP BY day, name
HAVING countries >= 3
ORDER BY day DESC, countries DESC;
```

How many days a topic stayed on a country's board: `SELECT country, name, COUNT(*) FROM trends GROUP BY country, name ORDER BY 3 DESC`.

## Good to know

- **A board is a snapshot.** Trends come and go within hours. Store `meta.fetched_at` with each row, as the script does, so you know exactly what moment a row describes.
- **Names differ by language.** The same story trends under different words in Japan and Brazil. Group by translated or normalised names if you compare countries.
- **`heat` is often null.** X shows a post count for some trends only. Rank is the field you can always compare.
- **Public boards only.** The personalised For you list is not available.
- **What a trend is about.** Pass the name to [X post search](https://okdata.online/apis/x/posts/search/) with `sort=top`; one page ($0.006) usually shows what drives it.
- **The official route.** X's own API serves [trends by WOEID](https://docs.x.com/x-api/trends/trends-by-woeid/introduction), for countries and also for cities and regions, and its [pricing page](https://docs.x.com/x-api/getting-started/pricing) lists trends at one US cent per request under pay-per-use. If you need city boards, or already hold an X developer account, use it.

For the single-country question, see [Twitter trends for one country](https://okdata.online/answers/x-trends-by-country-api/). Trends and search together are the core of the [trend research](https://okdata.online/solutions/trend-research/) workflow.

## What the example costs

One daily snapshot of the X trends boards of 10 countries: US, GB, JP, IN, BR, DE, FR, ID, MX and TR

| Endpoint | Calls | Price | Subtotal |
|---|---|---|---|
| [X trending topics](https://okdata.online/apis/x/trends/list/) | 10 | $0.012 | $0.12 |
| Total | 10 |  | $0.12 |

Prices in force when this page was built. A call that reached the platform is charged even when it comes back empty or fails.

## In your AI (MCP)

Connect the MCP server once, then say what you want. The agent finds these endpoints, reads their prices and calls them on your balance.

Say: Get the current X trends for US, GB, JP, IN, BR, DE, FR, ID, MX and TR and give me one table: country, rank, trend and post volume where X shows one. Then tell me which trends appear in more than one country.

```json
{
  "endpoint": "x.trends.list",
  "params": {},
  "idempotency_key": "<a new UUID>"
}
```

MCP: `https://api.okdata.online/mcp`

## Endpoints in this guide

- [X trending topics](https://okdata.online/apis/x/trends/list/) `x.list.trends`: $0.012 per call · about 30 board entries per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [Do the US and Mexico trend on the same things on X?](https://okdata.online/answers/x-trends-us-vs-mexico-overlap/)
- [How do I give my AI agent live X (Twitter) search without the official X API?](https://okdata.online/answers/ai-agent-live-x-search/)
- [How do I get Twitter trending topics for a specific country through an API?](https://okdata.online/answers/x-trends-by-country-api/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [X trending topics: today’s list](https://okdata.online/tools/hot-search/x/)

## Sources

- [X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing) (read 2026-11-12)
- [X API: Trends by WOEID](https://docs.x.com/x-api/trends/trends-by-woeid/introduction) (read 2026-11-12)
