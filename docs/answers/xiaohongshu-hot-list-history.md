Canonical page: https://okdata.online/answers/xiaohongshu-hot-list-history/

# Where can I see past Xiaohongshu (RedNote) trending lists?

> RedNote only shows the trending list as it is right now. Where to see earlier days, what your own daily archive costs, and what 21 days of our archive show: 71% of notes trend for one day.

**Short answer: **The RedNote app only shows the current trending list; past lists exist only where someone saved them. okdata saves the RedNote trending list every day and shows each day for free: [RedNote trending archive](/tools/hot-search/xiaohongshu/). To keep your own, the [RedNote trending list endpoint](/apis/xiaohongshu/trends/list/) returns the whole list in one call at $0.035; once a day for a year is $12.775.

If you want to know which notes trended on RedNote last week, or how high your brand's post got, the app can't tell you. The trending list only shows the present; once a note drops off, it is gone. Any history that exists is there because someone saved the list each day.

## Use the archive that already exists

We have saved the RedNote trending list every day since 12 November 2026, and each day is public:

- Latest: [RedNote trending](/tools/hot-search/xiaohongshu/)
- A given day: add the date, for example `/tools/hot-search/xiaohongshu/2026-12-05/`

Each entry has the rank, the note title (with an English translation) and the note link; no sign-up is needed to read it. There are gaps: 27 November and 29 November to 2 December were not saved.

## What 21 days of the archive show

Up to 7 December the archive holds 21 days, 380 list slots and 238 different notes.

| Days on the list | Notes | Share |
|---|---|---|
| 1 | 168 | 71% |
| 2 | 16 | 7% |
| 3 | 45 | 19% |
| 4 | 6 | 3% |
| 7 | 3 | 1% |

Seven in ten notes trend for one day and are gone the next. If you follow RedNote trends for marketing, check at least daily; look every few days and you miss most of them.

The three longest runs lasted seven days each, between 14 and 22 November, and all were practical how-tos or everyday scenes: home-made candied apples, clearing a fogged car window in winter, a day out with friends. Their rank held steady too: the window-fog note stayed between 7th and 14th all week. Content people can use this week outlasts one-off news.

## Keep your own archive

For more frequent snapshots, or a record that starts on a day you choose, pull the list yourself. The [RedNote trending list endpoint](/apis/xiaohongshu/trends/list/) returns the whole list in one call:

| How often | Calls a month | A month | A year |
|---|---|---|---|
| Once a day | 30 | $1.05 | $12.775 |
| Every 6 hours | 120 | $4.20 | $51.10 |
| Every hour | 720 | $25.20 | $306.60 |

```python
# crontab: 0 9 * * *  python3 archive_xhs_trending.py
import json, os, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/list/trends",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=60,
)
body = r.json()
if body["code"] == "ok":
    with open("xhs_trending.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": body["meta"]["fetched_at"], "items": body["data"]["items"]}, ensure_ascii=False) + "\n")
```

## Limits

- No backfill: the endpoint can't return lists from before you started, and our archive starts on 12 November 2026.
- RedNote's list is a list of notes with no heat score, so you get rank and days on the list, not volume.
- Main list only, no category lists.

New keys come with $0.20 of free credit, enough for a daily snapshot for a long time. [Get a key in the console](/console/). For how long trends last on other Chinese platforms, see [how long Chinese trending topics last](/answers/china-trending-topics-how-long/).

## Endpoints used

- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How long do topics stay on Weibo's hot search compared with Xiaohongshu and Douyin?](https://okdata.online/answers/weibo-hot-search-one-day-topics/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-07): 

- https://github.com/ctts/TopSearch/issues/6

Updated 2026-12-07
