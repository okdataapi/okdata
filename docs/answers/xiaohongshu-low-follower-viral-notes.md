Canonical page: https://okdata.online/answers/xiaohongshu-low-follower-viral-notes/

# How do I find RedNote posts that went viral from small accounts?

> Xiaohongshu's daily board of notes that took off from small accounts: 50 a day by category, with author followers, likes, saves, comments and shares. A test of the Dec 9 board, with code and cost.

**Short answer: **Call the okdata Xiaohongshu low-follower breakout board with a first day (since) and a category, for $0.016 a call. It returns up to 50 notes, each with title, text, author and their followers, publish time, likes, saves, comments and shares. On December 11 we pulled the December 9 board: 40 of the 50 authors had under 1,000 followers and 15 had under 100, while the median note had 30,000 likes. The board for a day appears around 18:00 China time the next day and goes back 28 days.

If you are planning content for Xiaohongshu (RedNote), big creators are a poor benchmark: their posts do well because of who posted them. Notes that took off from accounts with a few hundred followers show what the topic, title and cover did on their own. The app does not make them easy to find, and search leans toward large accounts. The breakout board lists them every day, by category, and you can go back 28 days.

## A test: the December 9 board

On December 11 we asked for `since=2026-12-09` in the default all-categories board and got 50 notes:

| Measure | Value |
|---|---|
| Authors under 1,000 followers | 40 |
| Authors under 100 followers | 15 |
| Median author followers | 216 |
| Median likes | 30,000 (lowest 10,000, highest 80,000) |
| Median saves | about 1,800 |
| Median comments | about 1,000 |
| Format | all 50 were image notes |
| Published | 8 on December 8, 42 on December 9 |

Without a date you get the board from seven days earlier. That gave us December 4: notes from the 3rd and 4th, a median author with about 470 followers, and a top note with 170,000 likes from an account with 6 followers.

Two things to know:

- **Yesterday's board is not out until about 18:00 China time.** Early on December 11, `since=2026-12-10` came back empty. For the newest board, ask for yesterday after 18:00 China time (10:00 UTC), or for the day before yesterday earlier in the day.
- **Counts are as Xiaohongshu shows them.** It displays anything over ten thousand as 1w+, and those come back as 10000, so 10000 usually means "ten thousand or more".

## Parameters and fields

[Xiaohongshu low-follower breakout notes](/apis/xiaohongshu/notes/breakouts/list/) takes two optional parameters:

- `since`: the first day, as YYYY-MM-DD in China time, up to 28 days back; seven days ago if left out. A call returns at most 50 notes, and in our tests that was the board for that day;
- `category`: one of 25 categories, in Chinese. The default is 综合全部 (all); others include 美味佳肴 (food), 时尚穿搭 (fashion), 化妆美容 (beauty), 居家装修 (home), 学习教育 (study), 宠物天地 (pets) and 数码科技 (tech).

Each note has its ID, link, title, text, images, author (name and followers), publish time, likes, saves, comments and shares. For a note's full text and hashtags, pass its ID to [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/); for the author, use [Xiaohongshu account profile](/apis/xiaohongshu/users/get/).

## Code: the last seven boards, ranked by likes per follower

```python
import os, csv, datetime, requests

CATEGORY = "化妆美容"                          # beauty
today = datetime.date.today()
seen, rows = set(), []
for back in range(2, 9):                      # from the day before yesterday, seven days back
    day = (today - datetime.timedelta(days=back)).isoformat()
    r = requests.get(
        "https://api.okdata.online/v1/xiaohongshu/notes/breakouts/list",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params={"since": day, "category": CATEGORY},
        timeout=60,
    )
    for x in r.json()["data"]["items"]:
        if x["id"] in seen:
            continue
        seen.add(x["id"])
        m, a = x.get("metrics") or {}, x.get("author") or {}
        fans = a.get("followers") or 0
        rows.append({
            "board": day, "title": x.get("title"), "followers": fans,
            "likes": m.get("likes"), "saves": m.get("favorites"), "comments": m.get("comments"),
            "likes_per_follower": round((m.get("likes") or 0) / max(fans, 1)), "url": x.get("url"),
        })

rows.sort(key=lambda r: r["likes_per_follower"], reverse=True)
with open("breakouts.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

On the December 9 board the median note earned about 200 likes per follower. The top of the sorted list is where the content, not the account, did the work.

## Cost

| Run | Calls | Cost |
|---|---|---|
| One day, one category | 1 | $0.016 |
| Seven days, three categories | 21 | $0.336 |
| 28 days back, one category | 28 | $0.448 |
| Full text of 20 of them | 20 | $0.90 |

## Other ways

For the odd idea, searching a keyword in the app and scrolling the newest notes from small accounts works. The board is for watching a few categories every day and keeping the history. Before posting your own copy, [check it for banned words](/answers/banned-words-check-post-copy/); for the Douyin side, see [Douyin low-follower viral videos](/answers/douyin-low-fan-viral-videos/).

## Endpoints used

- [Xiaohongshu low-follower breakout notes](https://okdata.online/apis/xiaohongshu/notes/breakouts/list/) `xiaohongshu.notes.breakouts.list`: $0.016 per call · about 50 posts per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I turn a Xiaohongshu share link (xhslink.com) into note data?](https://okdata.online/answers/xiaohongshu-note-from-share-link/)
- [How do I export every note from a Xiaohongshu creator's profile?](https://okdata.online/answers/xiaohongshu-export-creator-notes/)
- [How do I collect likes, saves and comments for all my Xiaohongshu campaign notes?](https://okdata.online/answers/xiaohongshu-note-metrics-after-campaign/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-11): 

- https://www.woshipm.com/share/5902052.html
- https://www.woshipm.com/operate/6089347.html

Updated 2026-12-11
