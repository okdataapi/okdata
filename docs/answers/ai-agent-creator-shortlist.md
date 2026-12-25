Canonical page: https://okdata.online/answers/ai-agent-creator-shortlist/

# Can an AI agent shortlist Xiaohongshu or Douyin creators for a campaign?

> Let an agent search Xiaohongshu PGY and Douyin Xingtu by follower band, read recent posts and rank creators against your brief, rates included. Steps and cost.

**Short answer: **Yes, if it has marketplace and content tools (for example through okdata): the agent searches PGY (蒲公英) or Xingtu with your follower band, which returns each creator's rates in yuan and median reads or views, then reads their recent notes to judge fit and ranks them against your brief. A Xiaohongshu shortlist from 3 PGY searches, recent notes for 40 creators and full PGY profiles for 20 finalists costs about $2.435.

A skincare brand needs 20 mid-tier Xiaohongshu creators, 10,000 to 100,000 followers, who post about sensitive skin (敏感肌), whose followers actually engage, and whose image note costs no more than ¥4,000. An agent can do the legwork in an afternoon: find who is booked for this topic, check their numbers and prices, read their latest notes, and hand you a ranked table with links and a sentence on why each one fits. You still make the call; the agent saves you the 200 profile visits.

## How the agent finds creators

1. **Search the marketplace.** [Xiaohongshu PGY creator search](/apis/xiaohongshu/pgy/creators/search/) with the topic as `query`, `followers_min=10000`, `followers_max=100000` and `sort=most_engagements`. Each page has 20 creators with followers, median reads and engagements of everyday notes, content categories and what an image note and a video note cost in yuan.
2. **Drop the misfits.** Over budget, obvious brand accounts, categories that do not match.
3. **Read recent work.** The PGY creator ID is the Xiaohongshu user ID, so [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/) takes it as is. The latest titles show whether sensitive skin is a habit or a one-off.
4. **Check finalists.** [Xiaohongshu PGY creator detail](/apis/xiaohongshu/pgy/creators/get/) adds likes and saves, content and feature tags, and whether each note type is open for orders now.
5. **Judge fit.** The LLM compares recent titles and tags with your brief, works out the price per 1,000 median reads, writes one line per creator and sorts.

Good creators who never joined PGY will not show up. To catch them, the agent can also run [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) and look at who writes the top notes.

For Douyin, swap in [Douyin Xingtu creator search](/apis/douyin/xingtu/creators/search/): same follower bounds plus `engagement_min`, with 30-day engagement rate, median views and the integrated and custom video prices in every result. The [Xingtu rate card](/apis/douyin/xingtu/creators/rates/get/) gives finalists' full price list.

## What a shortlist costs

| Step | Calls | Cost |
|---|---|---|
| 3 PGY searches, 60 creators with rates | 3 | $0.135 |
| Recent notes for 40 creators | 40 | $1.40 |
| PGY detail for 20 finalists | 20 | $0.90 |
| Total, Xiaohongshu | 63 | $2.435 |
| Douyin: 3 Xingtu searches and 20 rate cards | 23 | $0.915 |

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

def image_note_price(c):
    return next((r["price"] for r in c["rates"] or [] if r["type"] == "image_note" and r["price"]), None)

found = {}
for kw in ["敏感肌 修护", "敏感肌 面霜", "换季 泛红"]:
    for c in get("/v1/xiaohongshu/search/pgy_creators", query=kw, followers_min=10000,
                 followers_max=100000, sort="most_engagements")["items"]:
        found[c["id"]] = c

shortlist = []
for c in found.values():
    price = image_note_price(c)
    if not price or price > 4000:
        continue
    notes = get("/v1/xiaohongshu/list/user_notes", id=c["id"], fields="title")["items"]
    shortlist.append({"name": c["name"], "url": c["url"], "followers": c["followers"],
                      "image_note_cny": price, "median_reads": c["median_views"],
                      "categories": c["categories"], "recent": [n["title"] for n in notes[:10]]})
# hand `shortlist` and your brief to the LLM: "rank by fit, one line each on why"
```

Over [MCP](/mcp/), an agent can run the same steps with `call`; ask it to state how many creators it will check before it starts.

## What the data still cannot tell you

- **Audience demographics.** Follower age, gender and city split stay in the PGY and Xingtu consoles, which is also where you book.
- **Final prices.** Rates are what creators list; fees and discounts are settled when you order on the platform.
- **Bought engagement.** High likes with almost no comments is a warning sign. Pull a page of [note comments](/apis/xiaohongshu/notes/comments/list/) on two or three notes before you commit.

## Other ways

Agencies and influencer platforms come with vetted lists and contracts, which matters for a large campaign. Subscription dashboards rank creators by category without code. An agent working from marketplace data is the quick first pass that tells you who to look at and what they will cost. If all you need is a filter by follower band and budget, see [shortlisting creators by follower range and price](/answers/creator-shortlist-followers-price/). More on this job: [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`: $0.045 per call · about 20 creators per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`: $0.045 per call
- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page
- [Douyin Xingtu creator rate card](https://okdata.online/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`: $0.045 per call
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Douyin Xingtu or Xiaohongshu PGY: which creator data do I need?](https://okdata.online/answers/xingtu-vs-pgy-creator-data/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [How do I shortlist creators by follower range and price on Douyin and Xiaohongshu?](https://okdata.online/answers/creator-shortlist-followers-price/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://skills.cat/skills/sandbaseai/sandbase-skills/kol-discovery
- https://www.amity.co/ai-labs/influmatch-ai

Updated 2026-11-12
