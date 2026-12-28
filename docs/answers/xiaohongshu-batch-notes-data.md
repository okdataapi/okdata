Canonical page: https://okdata.online/answers/xiaohongshu-batch-notes-data/

# How do I get Xiaohongshu (RedNote) note data in bulk?

> Choose by what you start from: a keyword, a creator or a list of links. A 28 Dec run: two search pages, 40 notes, no repeats. Search shows ~60 characters of text; details add full text and hashtags.

**Short answer: **With okdata's RedNote (Xiaohongshu) endpoints, the route depends on what you start from: a keyword goes through note search, about 20 notes a page for $0.045; a creator goes through their note list, about 20 notes a page for $0.035; a list of note links goes through note details at $0.045 each. No RedNote login is involved, the calls work the same from servers outside China, and 1,000 notes by keyword cost about $2.25.

Batch-saving RedNote notes with a downloader or a browser script tends to break partway through. In an [issue on an open-source RedNote downloader](https://github.com/JoeanAmier/XHS-Downloader/issues/508), a user reports that single notes and small batches work, but after about 60 notes in a row every request comes back "failed to fetch data". Another commenter tried to save every post from one account and was logged out of the browser soon after. Going in as a guest doesn't help either: a market-research project [checked two note pages without logging in](https://github.com/donghyq/market-radar/issues/5), and both redirected to the login page.

With an API, your own account stays out of it, and the calls behave the same from a laptop in Berlin or a server in Virginia. Which call you make depends on what you start from.

## Three routes, by what you have

| What you have | Endpoint | Per call | Price | Typical use |
|---|---|---|---|---|
| A keyword | [RedNote note search](/apis/xiaohongshu/notes/search/) | about 20 notes | $0.045 | topic research, category share of voice, finding hit posts |
| A creator's profile link or user ID | [Creator's note list](/apis/xiaohongshu/users/notes/list/) | about 20 notes, newest first | $0.035 | studying a rival account, catching new posts |
| A list of note links | [Note details](/apis/xiaohongshu/notes/get/) | 1 note, with full text and hashtags | $0.045 | you have the list and need full text and fresh counts |
| A note whose comments you want | [Note comments](/apis/xiaohongshu/notes/comments/list/) | about 10 comments | $0.06 | what buyers say about a product |

Search and the creator list both page with a cursor: pass `page.next_cursor` back as `cursor` until `page.has_more` is false. Search also takes `sort` (`general`, `latest`, `popular`), `type` (`image`, `video`) and `time` (`day`, `week`, `half_year`). If all you have is a share link, call [creator profile](/apis/xiaohongshu/users/get/) with `url=` first to get the user ID.

## A real run: two pages of 护手霜 推荐, then the author

On 28 December at 03:27 UTC we searched 护手霜 推荐 ("hand cream recommendations") with the default general sort and read two pages. Each page held 20 notes, no note appeared on both, and the second page still reported more.

- 30 of the 40 were image posts and 10 were videos. The median note had a little over 600 likes; 6 had more than 10,000 and 9 had fewer than 100.
- General sort is not newest-first. Only 11 of the 40 were posted in the last 30 days, 19 were more than three months old, and the oldest dated from February 2025. Add `sort=latest` or `time=week` when you want recent posts.
- The most-liked note was a video with 55,000 likes and 20,000 saves, posted on 9 January 2026. In search results its text stopped after 59 characters and carried no hashtags. One detail call returned all 470 characters and 14 hashtags. Only 12 of the 40 search results carried any hashtags at all.
- The author's note list told a different story. Its first page held 20 notes posted between 9 and 26 December, 16 of them videos, with a median of 1 like, a best of 37, and 6 with none. The 55,000-like video was a one-off. Before you pick creators from search results, pull a page of their recent notes.

The four calls (two searches, one detail, one list) cost $0.17.

## What search gives you, and what details add

| | Note search | Note details |
|---|---|---|
| Title, type, publish time, images | yes | yes |
| Text | first ~60 characters | full text (470 characters here) |
| Hashtags | on 12 of the 40 | yes (14 here) |
| Likes, saves, comments, shares | yes | yes, as of the moment you call |
| Views | no, RedNote doesn't publish them | no |
| Author's follower count | no | no; use [creator profile](/apis/xiaohongshu/users/get/) |

Missing fields are listed in each response's `meta.unavailable`: views are marked `platform` (RedNote itself doesn't publish them) and follower counts `capability` (these endpoints don't carry them).

So the cheap order is: draw the circle with search or a creator list, 20 notes a call; drop what you don't need by likes and date; then fetch details only for what is left. The text comes back in Chinese (`lang: "zh"`). If your team reads English, translate after that filtering step, and you translate far fewer notes.

## What 1,000 notes cost

| Task | Calls | Cost |
|---|---|---|
| Search 1,000 notes by keyword | about 50 pages | $2.25 |
| Details for the 100 most-liked of them | 100 | $4.50 |
| Details for all 1,000 | 1,000 | $45.00 |
| Every note of a creator with 300 posts | 15 pages | $0.525 |

How deep one keyword goes is set by RedNote, for every tool alike (see [why Xiaohongshu search stops after about 200 notes per keyword](/answers/xiaohongshu-search-result-limit/)). To reach 1,000 notes, search synonyms and long-tail variants such as 护手霜 推荐, 护手霜 平价 (budget hand cream) and 护手霜 学生党 (hand cream for students), try a second sort on each, and dedupe by note ID. Use the Chinese terms people type on RedNote; a translation model can suggest them if your brand is known by an English name.

## Code: several keywords, dedupe, details for the top notes

```python
import csv
import os

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
KEYWORDS = ["护手霜 推荐", "护手霜 平价"]  # your search terms, in Chinese
PAGES = 3  # pages per keyword, about 20 notes each
DETAIL_TOP = 20  # how many of the most-liked notes get a detail call


def get(path, **params):
    resp = requests.get(API + path, headers=HEADERS, params=params, timeout=90)
    resp.raise_for_status()
    return resp.json()


notes = {}  # note ID -> the search result that first found it
for kw in KEYWORDS:
    cursor = None
    for _ in range(PAGES):
        params = {"query": kw, "sort": "general"}
        if cursor:
            params["cursor"] = cursor
        body = get("/v1/xiaohongshu/search/notes", **params)
        for n in body["data"]["items"]:
            notes.setdefault(n["id"], {**n, "keyword": kw})
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

likes = lambda n: n["metrics"].get("likes") or 0
top = sorted(notes.values(), key=likes, reverse=True)[:DETAIL_TOP]
details = {n["id"]: get("/v1/xiaohongshu/get/note", url=n["url"])["data"]["item"] for n in top}

with open("rednote_notes.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["keyword", "title", "type", "published", "likes", "saves", "comments", "shares", "hashtags", "text", "url"])
    for n in notes.values():
        full = details.get(n["id"], n)  # full text where we fetched details, the search snippet elsewhere
        m = full["metrics"]
        w.writerow([n["keyword"], full.get("title") or "", full["type"], full["published_at"][:10],
                    m.get("likes"), m.get("favorites"), m.get("comments"), m.get("shares"),
                    " ".join(full.get("hashtags") or []), full.get("text") or "", full["url"]])
print(len(notes), "notes written to rednote_notes.csv")
```

The file is written as `utf-8-sig`, so Excel opens the Chinese text without garbling it. `published_at` is in UTC.

## FAQ

**Do I need a RedNote account, and can it get banned?** No account is involved. The calls read public notes, so there is nothing of yours to ban. For what to watch out for with your own scraper, see [will scraping Xiaohongshu get my account banned?](/answers/xiaohongshu-scraping-account-ban-risk/)

**Can I get view counts?** No. RedNote doesn't publish views, and responses say so with `metrics.views: platform`. Compare notes on likes, saves and comments instead.

**And the comments?** Use [note comments](/apis/xiaohongshu/notes/comments/list/), about 10 a page, paged the same way. A full walkthrough is in [how do I export all comments from a Xiaohongshu note to Excel or CSV?](/answers/xiaohongshu-export-note-comments/)

**I want a tidy .xlsx.** See [how do I export RedNote search results to Excel?](/answers/xiaohongshu-search-export-excel/) For one creator's whole profile, see [how do I export every note from a Xiaohongshu creator's profile?](/answers/xiaohongshu-export-creator-notes/)

**I only want new notes each day.** Search with `sort=latest`, compare against yesterday's note IDs, and anything unseen is new. See [how do I monitor a keyword on Xiaohongshu and collect new notes every day?](/answers/xiaohongshu-keyword-monitoring-new-notes/)

**Doesn't RedNote have an official API?** Its Open Platform serves shops and the software vendors who build for them; it has no note or comment endpoints. See [what the Xiaohongshu Open Platform API offers](/answers/xiaohongshu-open-platform-api/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [Xiaohongshu user ID vs 小红书号: which one does an API need?](https://okdata.online/answers/xiaohongshu-user-id-vs-red-id/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

- [GitHub: JoeanAmier/XHS-Downloader issue #508 (batch limit)](https://github.com/JoeanAmier/XHS-Downloader/issues/508) (read 2026-12-28)
- [GitHub: donghyq/market-radar issue #5 (login barriers by data channel)](https://github.com/donghyq/market-radar/issues/5) (read 2026-12-28)

Where people asked this (read 2026-12-28): 

- https://github.com/JoeanAmier/XHS-Downloader/issues/508
- https://github.com/donghyq/market-radar/issues/5

Updated 2026-12-28
