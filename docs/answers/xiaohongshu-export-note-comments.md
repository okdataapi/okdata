Canonical page: https://okdata.online/answers/xiaohongshu-export-note-comments/

# How do I export all comments from a Xiaohongshu note to Excel or CSV?

> Page through every top-level comment on a Xiaohongshu note by API and save it as CSV: the fields, the cost per 1,000 comments, and why counts differ from the app.

**Short answer: **Call the okdata Xiaohongshu note comments endpoint with the note ID and keep passing the cursor until it runs out; each page of about 10 comments costs $0.06. 1,000 comments take 100 calls and cost $6.00, with text, time, likes, reply count and IP location for each.

A competitor's product note has 2,000 comments and you want them in a spreadsheet to read what people actually complain about. Scrolling in the app stops loading after a while, and scrapers often return only the first ten comments or time out halfway. Here is the approach that runs to the end. The comments endpoint pages through all of them for you, and a short script writes the CSV.

## The endpoint

[Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/) takes the note ID and returns about 10 comments per call, each with the comment text, the time it was posted, the commenter's name and ID, likes, the number of replies under it and the IP location Xiaohongshu shows. `page.next_cursor` points at the next page; when `page.has_more` is false you have them all.

The note ID is the 24-character string after `/explore/` in the link. If you only have an xhslink.com share link, call [note detail](/apis/xiaohongshu/notes/get/) once with `url=` and read `id` from the result.

## Cost

| Comments | Calls | Cost |
|---|---|---|
| 200 | 20 | $1.20 |
| 1,000 | 100 | $6.00 |
| 2,000 | 200 | $12.00 |

Every page is charged when it comes back. Set a page cap if you only want a sample.

## Script: note ID to CSV

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/note_comments"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
note_id, cursor, max_pages = "6650a1b2000000001e00abcd", None, 200

with open("comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["published_at", "author", "text", "likes", "replies", "ip_location"])
    for _ in range(max_pages):
        params = {"id": note_id, **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
        for c in body["data"]["items"]:
            w.writerow([c["published_at"], c["author"]["name"], c["text"], c["likes"], c["replies"], c["ip_location"]])
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
```

`utf-8-sig` makes Excel open the Chinese text correctly.

## Why you get fewer rows than the counter

- The comment count on the note includes replies. This endpoint returns top-level comments; replies are counted in each row's `replies` but not listed.
- Comments the author or the platform has hidden or deleted are not public.
- Commenter follower counts are null here; look up interesting commenters with the [account profile](/apis/xiaohongshu/users/get/).

## Other ways

For one note, copying by hand is fine. MediaCrawler can collect comments and replies with a logged-in account if you accept the account risk. For comment reports across dozens of notes, the [word-of-mouth](/solutions/word-of-mouth/) page shows how to go from search to comments to a summary.

## Endpoints used

- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Xiaohongshu (RedNote) note data in bulk?](https://okdata.online/answers/xiaohongshu-batch-notes-data/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/cv-cat/Spider_XHS/issues/73
- https://github.com/ReaJason/xhs/issues/45
- https://github.com/cv-cat/Spider_XHS/issues/14

Updated 2026-11-12
