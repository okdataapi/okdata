Canonical page: https://okdata.online/answers/xiaohongshu-scrape-without-cookie-login/

# How can I collect Xiaohongshu data without cookies or scanning a QR code every day?

> Xiaohongshu scrapers need a logged-in cookie that expires and a QR scan to renew it. How to run a scheduled Xiaohongshu job on a server with only an API key.

**Short answer: **Use an API that does not run on your login. With okdata a scheduled job sends only an API key, so there is no cookie to expire and no QR code to scan; a daily keyword pull of three search pages costs $0.135, and a creator's latest notes $0.035 per page.

Most Xiaohongshu tools work like this: open a browser, scan a QR code with your phone, save the cookie, run. That is fine on a laptop on Tuesday afternoon. It falls apart when the job should run at 7 am on a server: the cookie expires after some days, the scan has to be repeated by a person, the tool sometimes reports "no login info" right after a successful scan, and some accounts get logged out after a handful of searches. A whole category of plugins now exists just to refresh cookies. Running the job on an API key instead of a login removes both the cookie and the QR scan.

## Run it on a key instead

With okdata your server holds one API key in an environment variable. The key does not expire on its own, and no browser or phone is involved, so the job can live in cron, GitHub Actions or a serverless function.

- [Xiaohongshu note search](/apis/xiaohongshu/notes/search/): new notes for a keyword, `sort=latest`.
- [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/): one creator's notes, newest first, about 20 per page.

## A daily job and its bill

| Daily task | Calls | Per day | Per 30 days |
|---|---|---|---|
| One keyword, 3 pages | 3 | $0.135 | $4.05 |
| 5 creators, first page | 5 | $0.175 | $5.25 |

## Cron-ready script

```python
# 0 7 * * *  python3 xhs_daily.py >> xhs.csv
import csv, os, sys, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/search/notes",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "露营 装备", "sort": "latest", "fields": "id,title,published_at,metrics.likes,url"},
    timeout=60,
)
r.raise_for_status()
out = csv.writer(sys.stdout)
for n in r.json()["data"]["items"]:
    out.writerow([n["id"], n["title"], n["published_at"], n["metrics"]["likes"], n["url"]])
```

If a call fails, the error body says whether it was charged (`charged: true` with the `amount` when it reached the platform) and whether to retry. Rate-limit headers (`X-RateLimit-Remaining`) tell a loop when to slow down. Details on the [errors page](/docs/errors/).

## What does not come with it

- Logged-in data: your own feed, saved notes, private notes and messages.
- View counts, which Xiaohongshu never shows publicly; `metrics.views` is null.
- The creator's name inside the account notes list. It is the account you asked for; call the [account profile](/apis/xiaohongshu/users/get/) once if you need it.

## When logging in is still right

If you manage your own brand account and want its private analytics, Xiaohongshu's creator center and its official open platform are the proper source, and they do require your login. For public notes on a schedule, a key is less work than a cookie. The [trend research](/solutions/trend-research/) page shows a daily keyword routine.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [What does the Xiaohongshu (RedNote) Open Platform API offer, who can apply, and what does it cost?](https://okdata.online/answers/xiaohongshu-open-platform-api/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [On Xiaohongshu (RedNote), are saves or likes the better sign that people want to buy?](https://okdata.online/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [Can an AI agent shortlist Xiaohongshu or Douyin creators for a campaign?](https://okdata.online/answers/ai-agent-creator-shortlist/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/ReaJason/xhs/issues/150

Updated 2026-11-12
