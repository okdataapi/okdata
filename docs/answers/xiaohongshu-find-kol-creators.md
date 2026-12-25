Canonical page: https://okdata.online/answers/xiaohongshu-find-kol-creators/

# How do I find Xiaohongshu KOLs in a niche and get their follower counts?

> Build a shortlist of Xiaohongshu (RedNote) creators for a niche from PGY and keyword search, with follower counts, median reads and rates for each one. Steps and cost.

**Short answer: **Search PGY (蒲公英), Xiaohongshu's creator marketplace, by niche with okdata: each page lists 20 creators with followers, median reads and image and video note rates for $0.045. To catch creators who are not on PGY, search notes by keyword and look up the authors; 5 PGY pages, 5 note searches and 40 author profiles cost $1.33.

A new outdoor brand wants 20 mid-sized Xiaohongshu creators who post about camping gear, with real engagement, before talking to an agency. Agencies send lists built on their own relationships. A list you build yourself, with follower counts and prices, gives you a baseline to compare against within a day.

## Route 1: creators who take brand deals

[Xiaohongshu PGY creator search](/apis/xiaohongshu/pgy/creators/search/) searches PGY, the marketplace where brands book Xiaohongshu creators, by what creators' notes are about. Pass the niche as `query` (露营装备), a follower band with `followers_min` and `followers_max`, and `sort=most_followers` or `most_engagements`. Every result already has the follower count, median reads and engagements of everyday notes, content categories and the image and video note rates in yuan. Five pages give you about 100 candidates.

For finalists, [Xiaohongshu PGY creator detail](/apis/xiaohongshu/pgy/creators/get/) adds likes and saves, content and feature tags, and whether each note type is open for orders.

## Route 2: everyone who writes about the niche

Not every good creator is on PGY. Run [note search](/apis/xiaohongshu/notes/search/) for five niche keywords (露营装备, 帐篷 推荐, 露营 新手) with `sort=popular` and deduplicate the authors; those who show up for several keywords are the ones the niche associates with the topic. Search results carry no follower counts, so look each author up with [account profile](/apis/xiaohongshu/users/get/) for followers, likes and saves, note count and bio. [Account notes](/apis/xiaohongshu/users/notes/list/) shows their last 20 notes if you want to check recent form.

The PGY creator ID is the Xiaohongshu user ID, so merging the two lists by ID tells you at once who among the authors takes brand deals.

## Cost

| Step | Calls | Cost |
|---|---|---|
| PGY, 5 pages, about 100 creators with followers and rates | 5 | $0.225 |
| Note search, 5 keywords | 5 | $0.225 |
| Profiles for 40 authors not on the PGY list | 40 | $0.88 |
| Total | 50 | $1.33 |
| Optional: recent notes for those 40 | 40 | $1.40 |

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

pgy = {c["id"]: c for c in get("/v1/xiaohongshu/search/pgy_creators", query="露营装备",
                                followers_min=10000, followers_max=200000, sort="most_engagements")["items"]}

authors = {}
for kw in ["露营装备", "帐篷 推荐", "露营 新手"]:
    for n in get("/v1/xiaohongshu/search/notes", query=kw, sort="popular")["items"]:
        authors[n["author"]["id"]] = n["author"]["name"]

for uid in [u for u in authors if u not in pgy][:40]:
    p = get("/v1/xiaohongshu/get/user", id=uid)["item"]
    print(p["name"], p["followers"], "not on PGY")
for c in pgy.values():
    print(c["name"], c["followers"], c["median_views"], [(r["name"], r["price"]) for r in c["rates"] or []])
```

## What this does not give you

- **Audience split and past sponsored deals.** The two steps above don't return them; they take separate calls. [PGY creator audience](/apis/xiaohongshu/pgy/creators/audience/get/) gives follower gender, age and region shares for $0.045 per creator, and [PGY creator notes](/apis/xiaohongshu/pgy/creators/notes/list/), filtered to sponsored notes, shows past partnerships and the brands for $0.075 a page. Both work only for creators listed on PGY.
- **Fake-follower checks.** Low likes or reads relative to followers is a hint, not proof.
- **Contact details.** Reach out through PGY or the channels on the creator's profile.
- **Final prices.** PGY rates are what creators list; fees and discounts are settled when you order.

## Alternatives

PGY's own console filters by category, price and audience and is where you book. Agencies add negotiation and relationships. Subscription dashboards rank creators by category without code. To filter by follower band and budget on Xiaohongshu and Douyin together, see [shortlisting creators by follower range and price](/answers/creator-shortlist-followers-price/). More on this workflow on [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`: $0.045 per call · about 20 creators per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`: $0.045 per call
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`: $0.045 per call
- [Xiaohongshu PGY creator notes](https://okdata.online/apis/xiaohongshu/pgy/creators/notes/list/) `xiaohongshu.pgy.creators.notes.list`: $0.075 per call · about 8 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Is there an API for Xiaohongshu PGY (Pugongying) creator data and rates?](https://okdata.online/answers/xiaohongshu-pgy-creator-data-api/)
- [How do I get a Xiaohongshu creator's follower count, likes and note count by API?](https://okdata.online/answers/xiaohongshu-creator-profile-followers/)
- [Can an AI agent shortlist Xiaohongshu or Douyin creators for a campaign?](https://okdata.online/answers/ai-agent-creator-shortlist/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/xpzouying/xiaohongshu-mcp/pull/729
- https://github.com/xpzouying/xiaohongshu-mcp/issues/396

Updated 2026-12-15
