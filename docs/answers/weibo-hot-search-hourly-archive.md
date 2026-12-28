Canonical page: https://okdata.online/answers/weibo-hot-search-hourly-archive/

# How do I save Weibo hot search every hour to build a history?

> Build your own Weibo hot search history: one call per hour, stored with time, rank and heat. Monthly cost, a cron-ready script, and what to watch for.

**Short answer: **Call okdata's Weibo hot search once an hour and append every row, stamped with the fetch time, to a file or table. Each snapshot is one call at $0.0025, so a month of hourly snapshots (720 calls) costs $1.80. The API keeps no history for you, so your archive starts on the day you start collecting.

A media researcher measuring how long topics stay on the board, or a brand team that wants proof its campaign peaked at number 3 last Tuesday night, needs something Weibo does not offer: the board as it looked at past moments. The practical answer is to take the snapshots yourself. One call to [Weibo hot search](/apis/weibo/trends/list/) returns the whole board, so an hourly cron job builds a clean time series with about twenty lines of code.

## Cost by sampling rate

| Sampling | Calls a month | Cost a month |
|---|---|---|
| Every hour | 720 | $1.80 |
| Every 30 minutes | 1,440 | $3.60 |
| Every 10 minutes | 4,320 | $10.80 |

Hourly is enough to measure how many hours a topic lasted and its peak rank. Topics that flash up and vanish within twenty minutes only show up at a 10-minute rate.

## A script for cron

```python
import csv, os, datetime, requests

hour = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H")
r = requests.get(
    "https://api.okdata.online/v1/weibo/list/trends",
    headers={
        "Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}",
        "Idempotency-Key": f"weibo-hot-{hour}",
    },
    params={"fields": "rank,name,heat"},
    timeout=30,
).json()
if r["code"] != "ok":
    raise SystemExit(f"{r['code']}: {r['message']}")

taken = r["meta"]["fetched_at"]
with open("weibo_hot.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for row in r["data"]["items"]:
        w.writerow([taken, row["rank"], row["name"], row["heat"]])
```

Run it with a crontab line such as `0 * * * * python3 /opt/weibo_hot.py`. The idempotency key is built from the hour, so if cron fires twice in the same hour the second run replays the stored board and costs nothing.

## Things that trip people up

- Ranks skip where a promoted row was removed. A gap in the ranks is not missing data.
- `heat` can be null for some rows. Keep the row; the rank still counts.
- If a call fails, for example with `busy`, it is charged once if it reached the platform. Retry a minute later instead of losing the hour, and log any hour you never got so gaps are visible in the analysis.
- Topic names change slightly as they evolve. Match them loosely when you count how long one topic lasted.

## When another route is better

- Need boards from before you started? Snapshots cannot backfill. Several open-source GitHub projects have committed the board to a repository for years; check whether their dates and sampling fit your study.
- Social listening suites sell historical hot search data with charts. They are worth paying for when you need years of backfill and no code at all.

More ideas for working with boards across platforms are on [trend research](/solutions/trend-research/), and every price is on the [pricing page](/pricing/).

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How can I track Weibo and Bilibili trends in English?](https://okdata.online/answers/track-weibo-bilibili-trends-in-english/)
- [How do I get alerted when my brand or a keyword hits Weibo hot search?](https://okdata.online/answers/weibo-hot-search-brand-alert/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/justjavac/weibo-trending-hot-search/issues/15
- https://github.com/justjavac/weibo-trending-hot-search/issues/1

Updated 2026-11-12
