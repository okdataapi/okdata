Canonical page: https://okdata.online/answers/xiaohongshu-search-export-excel/

# How do I export RedNote (Xiaohongshu) search results to Excel?

> Search RedNote page by page, keep one row per note ID and write an .xlsx. In a real run 120 rows held 98 notes, and search returned only the first 60 characters of each note.

**Short answer: **Call okdata's RedNote note search for each keyword, follow the cursor from page to page, keep one row per note ID and write the rows to an .xlsx. A page holds about 20 notes at $0.045, so 1,000 rows cost about $2.25. Search results carry only the first 60 or so characters of each note: for the full text, hashtags and IP location, fetch the notes you keep one at a time, $0.045 each.

A brand selling into China, or an agency working for one, usually wants the same sheet every quarter: what RedNote users post about the category, with the link, date, author and likes of each note, so someone can filter it and translate the best rows. RedNote has no export button. The scraper scripts people share need a logged-in cookie and break often; one GitHub issue about such a script is simply "the sheet has a header row and nothing else". The job is three steps: search page by page, clean the rows, and write a file Excel opens without mangling.

## Steps

### 1. Search page by page

Call [RedNote note search](/apis/xiaohongshu/notes/search/) with `query`, written the way a user in China would type it into the search box. RedNote is a Chinese-language app, so English keywords find little: 防晒霜 推荐 means "sunscreen recommendations" and 敏感肌 防晒 "sunscreen for sensitive skin". Optional: `sort` (`general`, `latest`, `popular`) and `type` (`video`, `image`). A page holds about 20 notes; pass `page.next_cursor` back as `cursor` until `page.has_more` is false. How deep one keyword goes is up to RedNote: see [why a RedNote keyword stops at about 220 notes](/answers/xiaohongshu-search-result-limit/).

Add `view=full` and each note gains an `ext` block of platform fields. Where it holds an `xsec_token`, keep it: passing it when you fetch the note later makes that read faster and more reliable ([what xsec_token is](/answers/xiaohongshu-xsec-token/)).

### 2. Clean the rows

- **One row per `id`.** Later pages repeat notes from earlier ones, and keywords overlap. Count notes, not rows.
- **Add Beijing time.** `published_at` is UTC; RedNote's users live on UTC+8, so a note posted before 8 a.m. in China lands on the previous day if you report by UTC date.
- **Counts are numbers.** Likes, saves, comments and shares come back as integers, not strings like "1.2万", so Excel sorts and sums them directly. RedNote does not publish views, so there is no views column.
- **Fill empty titles.** RedNote lets people post without a title; use the start of the text instead so the row is recognisable.

### 3. Write the file

Write an .xlsx with openpyxl: Chinese text and emoji survive as they are, and the 24-character note ID stays text. If you need CSV, save it as UTF-8 with a BOM (`utf-8-sig` in Python), or Excel on Windows shows the Chinese as gibberish; for a file that is already garbled, use Data > From Text/CSV and pick UTF-8.

## A real run: two keywords, three pages each

On 9 December we searched 防晒霜 推荐 and 敏感肌 防晒 in the default order, three pages each: six calls, $0.27.

| | 防晒霜 推荐 | 敏感肌 防晒 |
|---|---|---|
| Rows returned | 60 | 60 |
| New notes on pages 1, 2, 3 | 20, 18, 7 | 20, 17, 17 |
| Distinct notes | 45 | 54 |

Only one note turned up under both keywords, so the 120 rows held 98 notes. The repeats came from paging deeper into the same keyword: page 3 of 防晒霜 推荐 had 7 notes not seen on pages 1 and 2.

Of the 98 notes, 62 were image posts and 36 videos, and 4 had no title. All had a date; the median note was 122 days old and only 10 were from the past week, because the default order is not by time (use `sort=latest` for fresh posts). Median likes were 267, the top note had 20,282, and 27 passed 1,000. No text ran past 60 characters and only 2 notes carried hashtags. Fetching one note in full gave 520 characters, 6 hashtags and the poster's IP location.

So treat search as the list, and fetch in full only the notes worth reading, summarising or translating.

## Cost

| Export | Calls | Cost |
|---|---|---|
| 1 keyword, 5 pages (about 100 rows) | 5 | $0.225 |
| 5 keywords, 5 pages each (about 500 rows before removing repeats) | 25 | $1.125 |
| Full text, hashtags and IP location for 50 notes you picked | 50 | $2.25 |

## Example

```python
import os, requests
from datetime import datetime
from zoneinfo import ZoneInfo
from openpyxl import Workbook        # pip install requests openpyxl

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BJ = ZoneInfo("Asia/Shanghai")

def get(path, params):
    return requests.get(API + path, headers=H, params=params, timeout=60).json()

# 1. Three pages per keyword; a note keeps the first row it appeared in
notes = {}
for kw in ["防晒霜 推荐", "敏感肌 防晒"]:
    cursor = None
    for _ in range(3):
        body = get("/v1/xiaohongshu/search/notes",
                   {"query": kw, "view": "full", **({"cursor": cursor} if cursor else {})})
        if body["code"] != "ok":
            raise RuntimeError(body["message"])
        for n in body["data"]["items"]:
            notes.setdefault(n["id"], {**n, "kw": kw})
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

# 2. Full text, hashtags and IP location for notes past 1,000 likes
#    (view=full: the default view cuts long text at 500 characters)
for n in notes.values():
    if n["metrics"].get("likes", 0) >= 1000:
        token = (n.get("ext") or {}).get("xsec_token")
        body = get("/v1/xiaohongshu/get/note",
                   {"id": n["id"], "view": "full", **({"xsec_token": token} if token else {})})
        if body["code"] != "ok":
            continue                 # deleted or made private since; skip it
        d = body["data"]["item"]
        n["full"] = (d.get("text"), " ".join(d.get("hashtags") or []), (d.get("ext") or {}).get("ip_location"))

wb = Workbook()
ws = wb.active
ws.append(["Keyword", "Note ID", "Link", "Type", "Title", "Text (start)", "Posted (Beijing)", "Likes", "Saves",
           "Comments", "Shares", "Author", "Author ID", "xsec_token", "Full text", "Hashtags", "IP location"])
for n in notes.values():
    t = n.get("published_at")
    t = datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(BJ).strftime("%Y-%m-%d %H:%M") if t else ""
    m, text = n["metrics"], n.get("text") or ""
    ws.append([n["kw"], n["id"], n["url"], n["type"], n.get("title") or text[:20], text, t,
               m.get("likes"), m.get("favorites"), m.get("comments"), m.get("shares"),
               n["author"]["name"], n["author"]["id"], (n.get("ext") or {}).get("xsec_token"),
               *n.get("full", ("", "", ""))])
wb.save("rednote_search.xlsx")
print(len(notes), "distinct notes")
```

## Traps

- **Search gives the opening, not the note.** The text in search results is a snippet of about 60 characters, and hashtags are mostly missing. Fetch the notes you analyse, with `view=full`.
- **Save images, not just their links.** The addresses in `images` carry `sign` and `t` parameters: they are signed links, and links like these usually stop working after a while. Download the covers you need on the day you export.
- **Deeper pages repeat more.** For a bigger sample, split the topic into narrower keywords rather than paging one keyword to the end.
- **For a running sheet, use `sort=latest`.** Run it daily and merge by `id`; a month of daily runs covers more than one big pull.
- **Translate after you export.** Add an English column with your own translation step, and keep the Chinese next to it: product names and slang often come out wrong.

## Related

- Try it without code: [RedNote search](/tools/xiaohongshu-search/) shows the notes RedNote ranks first for a keyword.
- Comments under one note instead: [export every comment on a RedNote note to Excel](/answers/xiaohongshu-export-note-comments/).
- Every note from one creator: [export all notes from a RedNote creator's profile](/answers/xiaohongshu-export-creator-notes/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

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
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [Import or export text (.txt or .csv) files](https://support.microsoft.com/en-us/office/import-or-export-text-txt-or-csv-files-5250ac4c-663c-47ce-937b-339e391393ba) (read 2026-12-09)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/) (read 2026-12-09)

Where people asked this (read 2026-12-09): 

- https://github.com/cv-cat/Spider_XHS/issues/78

Updated 2026-12-09
