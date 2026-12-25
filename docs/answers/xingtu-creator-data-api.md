Canonical page: https://okdata.online/answers/xingtu-creator-data-api/

# Is there an API for Douyin Xingtu creator data? Official open platform vs third-party

> What Ocean Engine's official platform gives for Xingtu (巨量星图) and who can use it; searching Douyin creators for rates and audience profiles without a Xingtu login. Real run, cost and code.

**Short answer: **Two kinds. Ocean Engine's official open platform serves Xingtu clients only, with post-campaign data for their own tasks and orders; it doesn't search other creators or return rate cards. okdata reads what Xingtu's creator marketplace shows brands: search creators by content or name, 20 per page for $0.005, with followers, 30-day engagement rate, median views and integrated and custom video rates (CNY); one creator's audience profile costs $0.005 and the full rate card $0.045.

An outdoor brand selling into China keeps its Douyin creator shortlist in a shared sheet. Every week someone on the China team logs into Xingtu (巨量星图), Douyin's creator marketplace, searches "camping" (露营), and copies follower counts and rates by hand; by the time the list is approved, half the numbers have moved. Headquarters wants the team's agent to refresh the list on its own, and the first question is whether Xingtu has an API you can call.

## What Douyin and Ocean Engine offer officially

- **The Xingtu console.** A brand with a Xingtu account searches creators, sees rates and audience profiles, and places orders. This is the official route, but the data stays in the web console.
- **Xingtu endpoints on Ocean Engine's open platform.** These serve Xingtu clients only and expose "the results of tasks a client has published on Xingtu": task lists, the orders under a task, post-campaign performance reports, the audience report of the ordered videos, and leads. They need a Xingtu client account's authorization and cover only campaigns you have already run. They don't search other creators or return creator rates.
- **"Xingtu data" on the Douyin Open Platform.** The Douyin Open Platform used to document Xingtu creator index and Xingtu creator ranking endpoints; on December 15, 2026 those pages showed "page not found".

So searching creators by topic, comparing rates and checking audiences before you book, with the data landing in your own sheet or agent, is not something the official APIs do. You either export from the console by hand or use a third-party API.

## What a third-party API returns

| You want | Endpoint | Price |
|---|---|---|
| Creators by content or name, with followers, 30-day engagement rate, median views and integrated and custom video rates | [Xingtu creator search](/apis/douyin/xingtu/creators/search/) | $0.005 per page |
| One creator's full rate card | [Xingtu creator rates](/apis/douyin/xingtu/creators/rates/get/) | $0.045 |
| Audience: gender, age, province, city, city tier, interests, Douyin's eight consumer segments, purchase categories and order values | [Xingtu creator audience](/apis/douyin/xingtu/creators/audience/get/) | $0.005 |
| 30- or 90-day median views, engagement and completion rates, expected cost per 1,000 views and per engagement | [Xingtu creator metrics](/apis/douyin/xingtu/creators/metrics/) | $0.005 |
| Xingtu's index score and its five sub-scores | [Xingtu creator scores](/apis/douyin/xingtu/creators/scores/get/) | $0.009 |

The `id` in search results is the Xingtu creator ID that the other endpoints take.

## A real run: "camping" (露营)

Searching by content for 露营 early on December 15 returned 20 creators on the first page, from 114,000 to 2.32 million followers. The first five, with their integrated-video rate and median views:

| | Followers | Integrated video rate (CNY) | Median views | Rate per 1,000 views (CNY) |
|---|---|---|---|---|
| #1 | 2.13M | 160,000 | 6.98M | 22.9 |
| #2 | 277K | 12,800 | 13K | 984.9 |
| #3 | 322K | 18,800 | 119K | 157.5 |
| #4 | 235K | 3,000 | 106K | 28.3 |
| #5 | 758K | 28,800 | 49K | 589.2 |

The most expensive creator on the list is the cheapest per 1,000 views. #2 has about an eighth of #1's followers and costs over 40 times as much per 1,000 views. Followers and list price alone will mislead you; read them with median views.

#1's audience profile: 66.4% women, 31 to 40 the largest age group (39.4%), 27.5% in tier-one cities, small-town youth the largest of the eight segments (21.8%), and orders under 50 yuan the most common (31.2%).

## Cost

| Task | Calls | Cost |
|---|---|---|
| 3 topics, 2 pages each | 6 | $0.03 |
| Audience for 30 shortlisted creators | 30 | $0.15 |
| Full rate cards for 10 of them | 10 | $0.45 |
| Total | 46 | $0.63 |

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

found = get("/v1/douyin/search/xingtu_creators", query="露营", search_by="content")["items"]
for c in found[:5]:
    plug = next((r["price"] for r in c["rates"] or [] if r["type"] == "integrated_video"), None)
    per_k = plug and c["median_views"] and round(plug / c["median_views"] * 1000, 1)
    print(c["name"], c["followers"], plug, "per 1k views:", per_k)

fans = get("/v1/douyin/get/xingtu_creator_audience", id=found[0]["id"])["item"]
print({g["name"]: round(g["share"], 3) for g in fans["gender"]})
```

## Limits to know

- **Rates are list prices.** Platform fees, discounts and package deals are settled when you order on Xingtu, so the final price can differ.
- **Only creators on Xingtu have data.** Creators who haven't joined Xingtu or don't take paid work won't show up.
- **Sponsored videos are not marked.** [Xingtu creator videos](/apis/douyin/xingtu/creators/videos/list/) mixes sponsored and regular videos, so past brand deals stay a console check.
- **Audience figures are Xingtu's.** The profile carries `measured_at`, and each share is of the listed segments' total.
- **Read-only.** Nothing logs into your Xingtu account, posts tasks or places orders.

## Other ways

With a Xingtu account, the console's filters, export and ordering are the official route, and post-campaign data for tasks you have run comes from Ocean Engine's open platform. MCN agencies quote directly and often go below list for packages. Subscription dashboards rank creators by category without code. To price a list of creators in one go, see [checking Xingtu rates in bulk](/answers/xingtu-creator-rates-bulk/); to choose between Douyin and Xiaohongshu creator data, see [Xingtu or PGY](/answers/xingtu-vs-pgy-creator-data/); to search Douyin, Xiaohongshu and Bilibili together, see [creator data and rates across three marketplaces](/answers/chinese-kol-data-rates-api/). Over [MCP](/mcp/), Claude or Cursor can run the same search from a plain request.

## Endpoints used

- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page
- [Douyin Xingtu creator rate card](https://okdata.online/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`: $0.045 per call
- [Douyin Xingtu creator audience](https://okdata.online/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`: $0.005 per call
- [Douyin Xingtu creator reach](https://okdata.online/apis/douyin/xingtu/creators/metrics/) `douyin.xingtu.creators.metrics`: $0.005 per call
- [Douyin Xingtu creator scores](https://okdata.online/apis/douyin/xingtu/creators/scores/get/) `douyin.xingtu.creators.scores.get`: $0.009 per call
- [Douyin Xingtu creator videos](https://okdata.online/apis/douyin/xingtu/creators/videos/list/) `douyin.xingtu.creators.videos.list`: $0.005 per call · about 20 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I check Douyin Xingtu creator rates in bulk?](https://okdata.online/answers/xingtu-creator-rates-bulk/)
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

- [Ocean Engine open platform: Xingtu (巨量引擎商业开放平台：巨量星图)](https://open.oceanengine.com/labels/13/docs/1696710606442496) (read 2026-12-15)
- [巨量星图 (Xingtu), Douyin's official creator marketing platform](https://www.xingtu.cn/) (read 2026-12-15)

Where people asked this (read 2026-11-12): 

- https://open.oceanengine.com/labels/13/docs/1696710606442496
- https://www.xingtu.cn/help-center/author/113055

Updated 2026-12-15
