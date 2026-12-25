Canonical page: https://okdata.online/answers/xiaohongshu-search-rank-tracking/

# How can I track where my notes rank in Xiaohongshu search for a keyword?

> Check daily where your brand's Xiaohongshu (RedNote) notes appear in search results for target keywords, what it costs, and why app results can differ.

**Short answer: **Run the keyword through the okdata Xiaohongshu note search with the default sort every day, read the first two or three pages and record the position of your note IDs or your account's notes. Each page of about 20 results costs $0.045, so 10 keywords checked to page 3 daily cost $40.50 a month.

Xiaohongshu works as a search engine for many buyers: they type "敏感肌 面霜" and read the top results before they buy. A skincare brand that paid for 20 notes wants to know whether any of them sit on the first page for its ten target keywords, and whether that changes week to week. It is SEO rank tracking, for Xiaohongshu. Searching each keyword on a schedule and recording where your note IDs appear does exactly that.

## How to measure it

Use [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) with the default `sort=general`, which is the ranking a searcher sees first.

1. For each keyword, fetch pages 1 to 3 (about 20 notes each).
2. Find your notes by `id`, or by `author.id` if you want every note from your brand account or your creators.
3. Store keyword, date, note ID and position. Position is the index across pages, starting at 1.

## Cost

| Setup | Calls per day | Per 30 days |
|---|---|---|
| 1 keyword, page 1 only | 1 | $1.35 |
| 10 keywords, pages 1–3 | 30 | $40.50 |
| 10 keywords, pages 1–3, weekly | — | $5.40 |

Weekly is enough for most brands; rankings move, but not hour by hour.

## Script

```python
import os, requests, datetime as dt

API = "https://api.okdata.online/v1/xiaohongshu/search/notes"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
mine = {"6650a1b2000000001e00abcd"}
for kw in ["敏感肌 面霜", "修护 面霜 推荐"]:
    params, pos = {"query": kw}, 0
    for _ in range(3):
        body = requests.get(API, headers=HEAD, params=params, timeout=60).json()
        for n in body["data"]["items"]:
            pos += 1
            if n["id"] in mine:
                print(dt.date.today(), kw, n["id"], pos)
        if not body["page"]["has_more"]:
            break
        params["cursor"] = body["page"]["next_cursor"]
```

## Read the numbers carefully

- The app personalizes results for each logged-in user, so a buyer's screen can differ from yours and from this measurement. Treat the position as a consistent, neutral benchmark, useful for trends over time, not a promise of what every user sees.
- Sponsored placements in the app may not show up the same way here; compare organic positions with organic positions.
- If a note disappears entirely, check it with [note detail](/apis/xiaohongshu/notes/get/); `not_found` means it was deleted or hidden.

## Alternatives

Checking ten keywords by hand on a phone each Monday works for a small brand and shows the personalized view. Some agencies sell Xiaohongshu ranking reports. For tracking competitors' notes in the same results, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Does Xiaohongshu have an official API for searching notes and reading comments?](https://okdata.online/answers/xiaohongshu-official-api/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/cv-cat/Spider_XHS/issues/152

Updated 2026-11-12
