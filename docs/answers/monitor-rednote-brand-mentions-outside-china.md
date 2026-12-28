Canonical page: https://okdata.online/answers/monitor-rednote-brand-mentions-outside-china/

# How do I monitor Xiaohongshu (RedNote) for brand mentions from outside China?

> Track what Chinese shoppers say about your brand on Xiaohongshu without a Chinese phone number, a VPN or an account: a daily keyword search sorted by newest, read in English by your AI.

**Short answer: **Run a okdata search for your brand name with sort=latest once or twice a day and keep only notes newer than your last run. No Xiaohongshu account, Chinese phone number or VPN is needed, and the results come back as JSON your AI assistant can translate and sort. One brand at one page a day costs $1.35 a month.

Xiaohongshu (RedNote) is where Chinese shoppers post try-ons, reviews, resale listings and complaints. For a brand sold in China, or bought there by travellers and resellers, it is the earliest place a problem shows up. From outside China it is hard to watch: the app wants a Chinese phone number, the web version shows little without logging in, and almost everything is in Chinese.

A daily search through an API gets around all three. You send the brand name, get the newest notes back as JSON, and let your AI assistant translate and group them.

## What a real day looks like

We searched `lululemon` sorted by newest on 2026-11-25 at 09:38 Beijing time. One page returned 19 notes, all posted in the previous hour (00:32 to 01:32 UTC):

| What the note was | Notes |
|---|---|
| Deals and group-buy discounts (an anniversary sale in Shanghai, "40% off") | 6 |
| Try-ons and colour reviews of new items | 5 |
| Second-hand listings ("出", selling) | 4 |
| Leaving the brand ("退坑") | 1 |
| No title, photo only | 4 |

Some notes fit two rows. The most-liked had 13 likes; for a big brand, one page of the newest results covers only about an hour. A smaller brand's page can cover days.

## The method

1. Call [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) with your brand name and `sort=latest`. Each note has `published_at`, title, text, images, hashtags, author and counts.
2. Keep notes newer than your last run; stop paging when a page reaches older ones.
3. Search the Chinese name and the common misspellings too (for example the brand's Chinese nickname). Shoppers use them as often as the English name.
4. For a note you want to read in full, fetch it with [note detail](/apis/xiaohongshu/notes/get/).
5. Hand the JSON to your AI with a short instruction: "Translate titles, group by deal / review / resale / complaint, list complaints first."

## What it costs

| Setup | Calls a day | Per 30 days |
|---|---|---|
| 1 brand name, 1 page a day (small brand) | 1 | $1.35 |
| 3 names (English, Chinese, nickname), 2 pages each | 6 | $8.10 |
| Big brand, 3 names every 4 hours, 2 pages | 36 | $48.60 |

Each search page is $0.045. New accounts usually get $0.20 of free credit.

## Script

```python
import os, requests, datetime as dt

URL = "https://api.okdata.online/v1/xiaohongshu/search/notes"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).isoformat()

def new_notes(name, pages=2):
    params, out = {"query": name, "sort": "latest"}, []
    for _ in range(pages):
        d = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
        items = d["data"]["items"]
        out += [n for n in items if n["published_at"] > since]
        if not items or items[-1]["published_at"] <= since or not d["page"]["next_cursor"]:
            break
        params["cursor"] = d["page"]["next_cursor"]
    return out

for name in ["lululemon", "露露乐蒙"]:
    for n in new_notes(name):
        print(n["published_at"][:16], n["metrics"]["likes"], n["title"] or n["text"][:40], n["url"])
```

Run it from cron or a GitHub Action each morning and send the output to your AI, Slack or email.

## Use it from an AI assistant

Connect okdata to Claude, ChatGPT or Cursor through [MCP](/mcp/) and ask in English: "Search Xiaohongshu for the newest notes about lululemon, translate the titles, and list any complaints." The assistant finds the search, checks the price and runs it.

## Common questions

**Do I need a Xiaohongshu account or a Chinese phone number?** No. The search reads public notes on our servers; your account is never involved.

**Can I filter by date?** There is no date parameter. Sort by newest and stop at your last run's timestamp, as in the script.

**Are comments included?** Search returns notes. Comments under a note come from the note comments endpoint, one call per page of comments.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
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
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-25): 

- https://marketingtochina.com/chinese-app-little-red-book/

Updated 2026-11-25
