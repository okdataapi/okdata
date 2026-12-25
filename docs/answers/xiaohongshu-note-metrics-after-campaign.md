Canonical page: https://okdata.online/answers/xiaohongshu-note-metrics-after-campaign/

# How do I collect likes, saves and comments for all my Xiaohongshu campaign notes?

> Pull current likes, saves, comments and shares for a list of Xiaohongshu (RedNote) campaign notes and their creators' followers for a post-campaign report.

**Short answer: **Put the note links or IDs in a list and call the okdata Xiaohongshu note detail endpoint for each one, $0.045 per note; add one account profile call per creator ($0.022) for follower counts. A 30-note campaign measured on day 1, day 7 and day 30 costs $4.71.

The campaign is over: 30 creators, 30 notes, and the brand wants a recap with likes, saves, comments and shares per note, plus an engagement rate per creator. Someone usually opens every note on a phone and types numbers into a sheet, then does it again a week later. A script does the same in a minute and stores the snapshot.

## The calls

- [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/), by `id` or by `url` (xhslink.com short links work): likes, saves (`favorites`), comments, shares, publish time, title and the author's user ID.
- [Xiaohongshu account profile](/apis/xiaohongshu/users/get/) per creator: followers, so you can compute engagement per follower.

## Cost

| Report | Calls | Cost |
|---|---|---|
| 30 notes, one snapshot | 30 | $1.35 |
| plus 30 creator profiles | 60 | $2.01 |
| 30 notes on day 1, 7 and 30, profiles once | 120 | $4.71 |

## Script

```python
import csv, os, requests, datetime as dt

API = "https://api.okdata.online"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
links = ["http://xhslink.com/a/AbCdEf", "https://www.xiaohongshu.com/explore/6650a1b2000000001e00abcd"]

with open(f"campaign-{dt.date.today()}.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["note_id", "author_id", "likes", "saves", "comments", "shares", "followers"])
    for link in links:
        n = requests.get(API + "/v1/xiaohongshu/get/note", headers=HEAD, params={"url": link}, timeout=60).json()["data"]["item"]
        u = requests.get(API + "/v1/xiaohongshu/get/user", headers=HEAD, params={"id": n["author"]["id"]}, timeout=60).json()["data"]["item"]
        m = n["metrics"]
        w.writerow([n["id"], n["author"]["id"], m["likes"], m["favorites"], m["comments"], m["shares"], u["followers"]])
```

If one creator appears twice, cache their profile instead of calling again.

## What a public API cannot tell you

- **Reads and impressions.** Xiaohongshu does not publish view counts, so `metrics.views` is null. Reads, impressions and the organic versus paid split are in the brand's PGY or ads report.
- **Deleted notes.** A note the creator removed returns `not_found`, which is still charged, so drop it from the next run. Keep the earlier snapshot; that is your proof it ran.
- **History.** Counts are as of the call. Store each snapshot with the date.

## Alternatives

If the campaign was booked through PGY, its order report gives reads and audience data for each note and should be the primary source; public counts are a cross-check and cover notes outside PGY too. For a recurring version of this report across competitors' campaigns as well, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [How do I find RedNote posts that went viral from small accounts?](https://okdata.online/answers/xiaohongshu-low-follower-viral-notes/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I turn a Xiaohongshu share link (xhslink.com) into note data?](https://okdata.online/answers/xiaohongshu-note-from-share-link/)
- [How do I export every note from a Xiaohongshu creator's profile?](https://okdata.online/answers/xiaohongshu-export-creator-notes/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/ReaJason/xhs/issues/107

Updated 2026-11-12
