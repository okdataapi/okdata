Canonical page: https://okdata.online/answers/xiaohongshu-xsec-token/

# Do I need an xsec_token to get a Xiaohongshu note, and how do I get one from a note ID?

> Why Xiaohongshu note links and web API calls now need xsec_token, why it cannot be computed from a note ID, and how to fetch a note by ID or link without handling tokens.

**Short answer: **On Xiaohongshu's own web API, yes: a note opened without the xsec_token that came with it from a search or feed is often refused, and the token cannot be derived from the note ID. Through okdata you pass just the note ID or a share link and get the note back for $0.045; tokens are handled on our side.

You have a spreadsheet of note IDs from last month's campaign and want fresh like and save counts. Opening `xiaohongshu.com/explore/<id>` in a script returns an empty page, a "note unavailable" message or a 461, while the same link copied from the app works. The difference is the `xsec_token` query parameter. Xiaohongshu attaches it to every note it shows you in search results, feeds and profiles, and checks it when the note is opened. It is issued by the server, tied to where you found the note, and expires. There is no formula to turn a note ID into a valid token, which is why "how do I get xsec_token from note_id" keeps coming up in scraper issue trackers.

## Fetch by ID or link instead

[Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) takes either `id` (the 24-character note ID) or `url` (a note page link or an xhslink.com share link). You do not send a token. You get the title, full text, every image or the video, likes, saves, comment and share counts, hashtags and the publish time.

If you are starting from keywords, [note search](/apis/xiaohongshu/notes/search/) returns note IDs ready for the detail call.

## What it costs

| Notes to refresh | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.045 |
| 100 | 100 | $4.50 |
| 1,000 | 1,000 | $45.00 |

If all you need are the counts of notes that rank for a keyword, search results already carry likes, saves and comment counts for about 20 notes per call.

## Example

```python
import os, requests

ids = ["6650a1b2000000001e00abcd"]
for note_id in ids:
    r = requests.get(
        "https://api.okdata.online/v1/xiaohongshu/get/note",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params={"id": note_id, "fields": "id,title,metrics.likes,metrics.favorites,metrics.comments"},
        timeout=60,
    )
    print(r.json()["data"]["item"])
```

With `view=full`, the token Xiaohongshu attached to the note, when there is one, comes back under `ext.xsec_token`, handy if you want to build a link a person can open.

## Gotchas

- Deleted or private notes return `not_found`, which is still charged as one call.
- `metrics.views` is null: Xiaohongshu does not publish view counts.
- There is no batch call for note detail; each note is one call and one charge.

## Alternatives

Open-source tools such as XHS-Downloader and Spider_XHS take a full link with its token and work well for one-off downloads from your own browser session. They break when the token is missing or stale. If you have only IDs, or you refresh the same notes every week, the ID-based call is simpler. The [competitor monitoring](/solutions/competitor-monitoring/) page shows a weekly refresh.

## Endpoints used

- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I export RedNote (Xiaohongshu) search results to Excel?](https://okdata.online/answers/xiaohongshu-search-export-excel/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/ReaJason/xhs/issues/128
- https://github.com/JoeanAmier/XHS-Downloader/issues/186
- https://github.com/cv-cat/Spider_XHS/issues/97

Updated 2026-11-12
