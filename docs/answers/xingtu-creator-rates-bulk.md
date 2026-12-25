Canonical page: https://okdata.online/answers/xingtu-creator-rates-bulk/

# How do I check Douyin Xingtu creator rates in bulk?

> Look up what a list of Douyin creators charge on Xingtu (巨量星图), integrated and custom video rates in yuan, without opening each profile. Steps, cost and code.

**Short answer: **Use okdata to search each creator on Xingtu by name; the search already returns their integrated and custom video rates in yuan, for $0.005 a search, then pull the full rate card of the ones you shortlist for $0.045 each. Pricing 60 creators both ways costs $3.00.

An agency gets a brief on Monday: the client's team picked 60 Douyin creators by hand and wants their prices by Wednesday. Opening 60 Xingtu pages and copying numbers into a sheet eats most of a day, and the sheet is stale a week later. With two calls per creator the same rate cards land in a spreadsheet in a few minutes, and you can run it again the morning the client signs.

## Two steps per creator

1. **Find the creator on Xingtu.** [Douyin Xingtu creator search](/apis/douyin/xingtu/creators/search/) with `search_by=name` matches the nickname you have. Each result already carries followers, the 30-day engagement rate, median views and the integrated and custom video prices. For a first budget check that is often all you need.
2. **Pull the full rate card** for the creators you will actually pitch. [Douyin Xingtu creator rate card](/apis/douyin/xingtu/creators/rates/get/) takes the Xingtu creator ID from step 1 and returns every kind of sponsored work the creator lists, its price in yuan, whether it is open for orders right now and how it is settled.

The Xingtu creator ID is not the Douyin account ID or sec_uid, so you go through the search first unless you saved the IDs from an earlier run.

## What it costs

| Step | Calls | Cost |
|---|---|---|
| Name search for 60 creators | 60 | $0.30 |
| Full rate cards for 60 | 60 | $2.70 |
| Total | 120 | $3.00 |

If you are browsing a niche rather than pricing a fixed list, a content search returns 20 creators with their headline prices for $0.005, so 1,000 creators cost $0.25. Most teams search wide, then buy full rate cards only for the final 20.

## Code

```python
import csv, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

rows = []
for name in ["creator nickname A", "creator nickname B"]:   # your list
    hits = get("/v1/douyin/search/xingtu_creators", query=name, search_by="name")["items"]
    if not hits:
        rows.append({"name": name, "status": "not found on Xingtu"})
        continue
    c = hits[0]                     # compare followers if two creators share a name
    card = get("/v1/douyin/get/xingtu_creator_rate", id=c["id"])["item"]
    for r in card["rates"]:
        rows.append({"name": c["name"], "followers": c["followers"], "work": r["name"],
                     "price_cny": r["price"], "open": r["available"]})

with open("xingtu_rates.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["name", "followers", "work", "price_cny", "open", "status"])
    w.writeheader()
    w.writerows(rows)
```

## What to watch for

- **The listed price is where talks start.** Xingtu shows what the creator lists; platform fees, discounts and package deals are settled inside Xingtu when you place the order.
- **Not every creator is on Xingtu.** Someone who never joined, or has not opened brand deals, will not turn up. Mark them and reach them another way.
- **Closed order types.** `available: false` means the creator lists that kind of work but is not taking it now.
- **Shared nicknames.** Check followers and avatar before trusting the first hit.
- **The audience profile is a separate call.** Rates carry no follower gender, age or region; [Xingtu creator audience](/apis/douyin/xingtu/creators/audience/get/) returns them by Xingtu ID for $0.005 per creator. Past brand orders stay in the Xingtu console: Xingtu's video data does not mark which videos were sponsored.
- A creator who is not found, or a call that fails at the platform, is charged like any call; see [error codes](/docs/errors/).

## Other ways

If you have a Xingtu advertiser account, the console's own filters and list export are the official route, and they include the audience profile you will want before signing. Ocean Engine's open platform also has Xingtu endpoints, but only for Xingtu clients and their own campaigns: task and order lists, post-campaign reports and the audience of the ordered videos. They don't search other creators or return rate cards. MCN agencies quote directly and often go below list for packages. Subscription dashboards rank creators by category without any code. The API route pays off when you price long lists again and again, or feed rates into your own sheet or agent. To find new creators instead of pricing known ones, see [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page
- [Douyin Xingtu creator rate card](https://okdata.online/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`: $0.045 per call
- [Douyin Xingtu creator audience](https://okdata.online/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`: $0.005 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Is there an API for Douyin Xingtu creator data? Official open platform vs third-party](https://okdata.online/answers/xingtu-creator-data-api/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [How much do Douyin and Xiaohongshu influencers charge? List prices in 11 categories (November 2026)](https://okdata.online/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [Douyin Xingtu or Xiaohongshu PGY: which creator data do I need?](https://okdata.online/answers/xingtu-vs-pgy-creator-data/)
- [How do I shortlist creators by follower range and price on Douyin and Xiaohongshu?](https://okdata.online/answers/creator-shortlist-followers-price/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.feishu.cn/content/7300803868723167234

Updated 2026-12-15
