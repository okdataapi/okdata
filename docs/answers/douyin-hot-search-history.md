Canonical page: https://okdata.online/answers/douyin-hot-search-history/

# Where can I get historical Douyin hot search data?

> Douyin shows only the current hot search board. How to build your own hourly archive of it, what a year of snapshots costs, and the other places history can come from.

**Short answer: **Douyin itself only shows the board as it is right now, so history has to be recorded by someone polling it. With okdata you can build your own archive: one call returns the whole board for $0.0025, so hourly snapshots cost $1.80 a month and $21.90 a year.

A researcher studying how public attention moves, or a brand checking whether last spring's campaign ever touched the hot list, needs what the board looked like weeks or months ago. Douyin does not offer that. The app shows the current board; once a topic drops off, it is gone from the list. Any history that exists was recorded by someone who polled the board at the time.

## Start recording now

[Douyin hot search board](/apis/douyin/trends/list/) returns the full current board, about 50 rows with rank, keyword and heat, in a single call. Store every snapshot with `meta.fetched_at` and you have a time series from today on.

| Frequency | Calls per month | Per month | Per year |
|---|---|---|---|
| Daily at 9:00 | 30 | $0.075 | $0.9125 |
| Hourly | 720 | $1.80 | $21.90 |
| Every 10 minutes | 4,320 | $10.80 | — |

Hourly is the usual choice: topics often enter and leave within a few hours, and daily snapshots miss them.

## A minimal archiver

```python
# crontab: 0 * * * *  python3 archive_douyin_hot.py
import json, os, requests

r = requests.get(
    "https://api.okdata.online/v1/douyin/list/trends",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=60,
)
body = r.json()
if body["code"] == "ok":
    with open("douyin_hot.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": body["meta"]["fetched_at"], "items": body["data"]["items"]}, ensure_ascii=False) + "\n")
```

A failed call that reached the platform is still charged; log it, and the next hour fills the gap. From the JSONL you can compute when a word first appeared, its peak rank and how long it stayed.

## Limits

- No backfill. The API cannot return the board as it was before you started recording.
- Main board only, not Douyin's category boards.
- `heat` is Douyin's own index, useful for ranking within a snapshot and for trends over time, not an exact count of searches.

## Where else history comes from

- **Hot-list archive projects.** Several open-source projects on GitHub save daily snapshots of Chinese hot lists, Douyin included. Check that they cover the dates and frequency you need before relying on them.
- **巨量算数 (Ocean Engine's index).** Gives search interest for a keyword over time, which answers "how hot was this topic" even if it never made the board.
- **Douyin's creator tools.** 抖音热点宝 shows recent hot topics with analysis for creators.

If your question is about a period that has already passed, start with those. For anything going forward, your own hourly archive is the most complete. See [trend research](/solutions/trend-research/) for what teams do with one.

## Endpoints used

- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [Is there an API for the Douyin hot search list?](https://okdata.online/answers/douyin-hot-search-api/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/ctts/TopSearch/issues/6

Updated 2026-11-12
