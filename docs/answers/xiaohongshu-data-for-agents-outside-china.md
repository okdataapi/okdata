Canonical page: https://okdata.online/answers/xiaohongshu-data-for-agents-outside-china/

# How can an AI agent outside China read Xiaohongshu instead of being sent to RedNote?

> Overseas IPs get redirected to RedNote and signing up wants a Chinese phone number. Give an agent abroad Xiaohongshu search, notes and hot topics with one API key.

**Short answer: **Have the agent call Xiaohongshu through an API that does the reading for it: okdata returns public Xiaohongshu notes to callers in any country, with no Xiaohongshu account and no Chinese phone number. A keyword search costs $0.045 for about 20 notes, and the hot topics list $0.035.

A brand team in Singapore wants its research agent to answer one question every week: what are Chinese women saying about sunscreen on Xiaohongshu right now? The agent runs on a server in Virginia. Browser-based Xiaohongshu tools get redirected to RedNote from an overseas IP, and signing up for an account usually asks for a mainland phone number. The way around both is to stop browsing. The agent calls an API, the API reads public Xiaohongshu pages, and the agent gets JSON wherever it runs.

## The three endpoints that cover most research

- [Xiaohongshu note search](/apis/xiaohongshu/notes/search/): notes for a keyword, sorted by relevance, newest or most popular.
- [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/): the full text and every image of one note, with likes, saves and comment count.
- [Xiaohongshu hot topics](/apis/xiaohongshu/trends/list/): what Xiaohongshu is suggesting to creators right now, with heat.

Search in Chinese. Most notes are written in Chinese, so 防晒霜 finds far more than sunscreen. Let the model translate the query on the way in and summarize in English on the way out.

## A weekly scan, priced

| Task | Calls | Cost |
|---|---|---|
| 10 Chinese keywords, 2 pages each | 20 | $0.90 |
| Hot topics, once a day for a week | 7 | $0.245 |
| Full text of the 30 most-liked notes | 30 | $1.35 |
| The whole weekly scan | 57 | $2.495 |

Prices are in US dollars. The balance is prepaid by card, Alipay or WeChat Pay, and a new key comes with $0.20 to try it.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def notes(query, pages=2):
    cursor, out = None, []
    for _ in range(pages):
        params = {"query": query, "sort": "popular",
                  "fields": "id,url,title,text,metrics.likes,metrics.favorites,published_at"}
        if cursor:
            params["cursor"] = cursor
        body = requests.get(API + "/v1/xiaohongshu/search/notes", headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        out += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return out

batch = notes("防晒霜 推荐")
print(len(batch), "notes; hand them to the model with: summarize in English, quote the original Chinese")
```

## Things that trip people up

- Xiaohongshu never shows view counts, so `metrics.views` is null. Likes, saves and comments are the signals to rank by.
- Each page is billed on its own. Two pages per keyword is usually enough for a weekly read.
- Only public notes come back; nothing behind a login, no private messages.
- The data is read live when you call. `meta.fetched_at` tells the agent how fresh it is.

## Other routes

A Chinese colleague with a Xiaohongshu account can search by hand, and for a one-off question that is often enough. Chinese subscription dashboards suit teams that want charts and creator rankings rather than raw data, though they are built for Chinese-speaking users and priced by the month. For a daily record without an agent, the open-source [xiaohongshu-keyword-monitor](https://github.com/okdataapi/xiaohongshu-keyword-monitor) script snapshots keywords and brand accounts into a CSV and reports new notes and the biggest movers, in English or Chinese. For the agent setup, see the [MCP page](/mcp/); for the kind of questions this answers, the [trend research page](/solutions/trend-research/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I build a swipe file of high-performing Xiaohongshu (RedNote) notes to find topics and study what works?](https://okdata.online/answers/xiaohongshu-viral-notes-library/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/pull/906
- https://github.com/xpzouying/xiaohongshu-mcp/issues/609
- https://github.com/xpzouying/xiaohongshu-mcp/issues/699

Updated 2026-11-20
