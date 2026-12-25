Canonical page: https://okdata.online/answers/xiaohongshu-export-creator-notes/

# How do I export every note from a Xiaohongshu creator's profile?

> List all of a Xiaohongshu (RedNote) creator's notes, newest first, with likes, saves and comments, and save them to a spreadsheet. Cost per creator and the gotchas.

**Short answer: **Give the okdata Xiaohongshu account notes endpoint the creator's user ID and follow the cursor; each page of about 20 notes costs $0.035. A creator with 300 notes takes 15 calls, $0.525, and you can stop early once you reach notes you already have.

You want to study a competitor's Xiaohongshu account: which notes took off, how often they post, which topics they repeat. That means every note on the profile in one sheet, with its numbers. Download tools save images but not a clean table, and scrapers often stop after the first screen or collect fewer notes than the profile shows. The account notes endpoint lists them all, page by page, and a short script turns that into a sheet.

## The calls

1. If you have a share link rather than an ID, call [account profile](/apis/xiaohongshu/users/get/) once with `url=`; the response gives the user `id` and the total note count in `posts`. A `xiaohongshu.com/user/profile/<id>` link already contains the ID.
2. Call [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/) with `id`. Each page holds about 20 notes, newest first, with title, type (image or video), cover images, publish time, likes, saves and comment counts.
3. Pass `page.next_cursor` back as `cursor` until `page.has_more` is false.

## Cost per creator

| Notes on the profile | Calls | Cost |
|---|---|---|
| 60 | 3 | $0.105 |
| 300 | 15 | $0.525 |
| 1,000 | 50 | $1.75 |

For a weekly refresh, fetch page one only and stop as soon as you see a note ID you already stored: usually $0.035 per creator per week.

## Script

```python
import os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/user_notes"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
params, rows = {"id": "5f1234567890abcdef123456"}, []

while True:
    body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
    rows += [(n["id"], n["title"], n["published_at"], n["metrics"]["likes"], n["metrics"]["favorites"]) for n in body["data"]["items"]]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(len(rows), "notes")
```

## Gotchas

- The list leaves the author's name out of each note; it is the account you asked for. `meta.unavailable` lists those fields.
- View counts do not exist publicly on Xiaohongshu, so `metrics.views` is null.
- For the full body text and every image of a note, [note detail](/apis/xiaohongshu/notes/get/) ($0.045 per note) is the complete source. Use it for the notes you will actually read.
- The public list can end a little short of the profile counter if the creator has hidden or restricted notes.

## Alternatives

XHS-Downloader is the better tool if you want the image and video files on disk from a few profiles. MediaCrawler's creator mode works with a logged-in account. For tracking several competitor accounts every week, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Xiaohongshu user ID vs 小红书号: which one does an API need?](https://okdata.online/answers/xiaohongshu-user-id-vs-red-id/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [How do I get a Xiaohongshu creator's follower count, likes and note count by API?](https://okdata.online/answers/xiaohongshu-creator-profile-followers/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/JoeanAmier/XHS-Downloader/issues/187

Updated 2026-11-12
