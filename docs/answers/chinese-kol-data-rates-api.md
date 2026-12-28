Canonical page: https://okdata.online/answers/chinese-kol-data-rates-api/

# Is there an API for Chinese influencer (KOL) data and rates?

> Yes: Douyin's Xingtu, Xiaohongshu's PGY and Bilibili's Huahuo list creators with followers, views and rate cards. Search all three from outside China; a real coffee run, priced.

**Short answer: **Yes. Chinese creators' rates are listed on three official marketplaces: Xingtu (星图) for Douyin, PGY (蒲公英) for Xiaohongshu and Huahuo (花火) for Bilibili, all built for advertisers with a Chinese business account. okdata searches all three from any country and returns each creator's followers, engagement, typical views or reads and rate card in yuan as JSON. A page of about 20 creators costs $0.005 on Xingtu, $0.045 on PGY and $0.028 on Huahuo.

A brand outside China usually meets Chinese creators through an agency deck: a few names, follower counts and one price each. The numbers behind those decks come from the platforms themselves. Douyin, Xiaohongshu and Bilibili each run an official marketplace where creators who take sponsorships list their prices, and the marketplace adds their followers, engagement and typical reach. Each one is built for advertisers with a verified Chinese business account, in Chinese, with its own login.

## Where the rates are listed

| Platform | Marketplace | What it lists | Search, ~20 creators | One creator |
|---|---|---|---|---|
| Douyin | Xingtu (星图) | Followers, 30-day engagement rate, median views, prices for an integrated and a custom video | [Xingtu creator search](/apis/douyin/xingtu/creators/search/), $0.005 | [Profile](/apis/douyin/xingtu/creators/get/), [audience](/apis/douyin/xingtu/creators/audience/get/) |
| Xiaohongshu | PGY (蒲公英) | Followers, median reads and engagements of everyday notes, prices for an image and a video note | [PGY creator search](/apis/xiaohongshu/pgy/creators/search/), $0.045 | [Profile](/apis/xiaohongshu/pgy/creators/get/), [audience](/apis/xiaohongshu/pgy/creators/audience/get/) |
| Bilibili | Huahuo (花火) | Followers, engagement rate, content tags, prices for integrated and custom videos and feed posts | [Huahuo creator search](/apis/bilibili/huahuo/creators/search/), $0.028 | [Profile with audience](/apis/bilibili/huahuo/creators/get/) |

Every search takes a keyword, typed in Chinese as a local user would, and a follower range. The answers come back with English field names (`followers`, `median_views`, `engagement_rate`, `rates`), and each rate has a type such as `integrated_video` or `image_note`, a price and the currency, CNY.

## A real run: coffee creators on all three

On 12 December 2026 we searched each marketplace for 咖啡 (coffee), limited to 100,000 to 1 million followers, and read the first page: 20 creators each. Three calls cost $0.078.

| Marketplace | Cheapest video or note, median | Middle half | Dearer format, median | Typical reach | Per 1,000 views or reads |
|---|---|---|---|---|---|
| Douyin Xingtu | Integrated video ¥10,000 | ¥6,000–17,175 | Custom video ¥12,500 | 41,548 plays | ¥291 |
| Xiaohongshu PGY | Image note ¥5,000 | ¥4,375–8,475 | Video note ¥7,650 | 5,602 reads (11 creators) | ¥1,012 (11 creators) |
| Bilibili Huahuo | Integrated video ¥3,700 | ¥1,200–5,000 | Custom video ¥7,850 | not in search results | n/a |

"Typical reach" is the median across creators of each one's median views (Douyin plays) or reads (Xiaohongshu note opens). The last column is the median of each creator's price divided by their own median, per 1,000. PGY showed read figures for 11 of its 20 creators, so its last two columns cover those 11.

## What stands out

- **Same niche, same size, three prices.** For creators with 100,000 to 1 million followers, a Bilibili integrated video listed at a median ¥3,700, a Xiaohongshu image note at ¥5,000 and a Douyin integrated video at ¥10,000.
- **Per reader, Xiaohongshu costs more than Douyin, and its readers do more.** ¥1,012 per 1,000 reads against ¥291 per 1,000 plays on Douyin; but the typical note got 11.5 likes, saves and comments per 100 reads, against 1.4 per 100 plays on Douyin.
- **Price per view varies enormously within one page.** The 19 Douyin creators with a price ranged from ¥5.7 to ¥7,895 per 1,000 plays. Follower counts alone tell you little; median views decide the value.
- **Keyword matches are loose.** 14 of the 20 Douyin creators list coffee tasting (咖啡品鉴) as a category; on PGY all but one were tagged food (美食); on Huahuo, lifestyle creators (生活, 日常) led with 9 of 20, then 4 food creators and 2 gaming ones. Read the categories before you shortlist anyone.

## Search all three in one script

```python
import os, statistics, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SEARCHES = {  # marketplace: (path, the format to compare, follower filter)
    "Douyin Xingtu": ("/v1/douyin/search/xingtu_creators", "integrated_video",
                      {"followers_min": 100000, "followers_max": 1000000}),
    "Xiaohongshu PGY": ("/v1/xiaohongshu/search/pgy_creators", "image_note",
                        {"followers_min": 100000, "followers_max": 1000000}),
    "Bilibili Huahuo": ("/v1/bilibili/huahuo/creators/search", "integrated_video",
                        {"min_followers": 100000, "max_followers": 1000000}),
}

for market, (path, post_type, size) in SEARCHES.items():
    body = requests.get(API + path, headers=H, timeout=60, params={"query": "咖啡", **size}).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{market}: {body['code']}: {body['message']}")
    creators = body["data"]["items"]
    prices = [r["price"] for c in creators for r in c.get("rates") or []
              if r["type"] == post_type and r.get("price")]
    print(f"{market}: {len(creators)} creators, median {post_type} ¥{statistics.median(prices):,.0f}")
```

The next page of any search is one more call with `cursor` set to the `page.next_cursor` you got back. With the [MCP server](/mcp/) connected, Claude or Cursor can run the same searches from a sentence: "Find coffee creators with 100k to 1M followers on Xingtu, PGY and Huahuo and compare their median rates."

## Before you book anyone

- Look at who follows them. The audience calls return the split of followers by gender, age, city and interests: [Douyin](/apis/douyin/xingtu/creators/audience/get/) $0.005 and [Xiaohongshu](/apis/xiaohongshu/pgy/creators/audience/get/) $0.045 a creator; on Bilibili the [Huahuo profile](/apis/bilibili/huahuo/creators/get/) includes it, $0.016.
- Compare against a wider sample: list prices in 11 categories are in [Douyin and Xiaohongshu creator rates](/answers/douyin-xiaohongshu-influencer-rates-2026/), and Huahuo's rankings for 7 sections in [Bilibili creator rates by section](/answers/bilibili-creator-rates-2026/).
- Weibo and Kuaishou creators can be found with [Weibo user search](/apis/weibo/users/search/) and [Kuaishou user search](/apis/kuaishou/users/search/), with followers but no rate cards; see [finding Weibo KOLs in a niche](/answers/weibo-find-kols-in-niche/).

## Limits

- These are list prices. The deal is agreed and paid inside each marketplace, under its own terms.
- Each figure comes from the first page of one search on one day, not a random sample of all creators.
- Douyin plays, Xiaohongshu reads and Bilibili views are counted differently; compare creators within one platform first.
- Only creators who joined a marketplace are listed there. The audience data is shares (gender, age, city), never a list of individual followers, and there are no contact details: bookings go through the marketplace.

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page
- [Douyin Xingtu creator profile](https://okdata.online/apis/douyin/xingtu/creators/get/) `douyin.xingtu.creators.get`: $0.005 per call
- [Douyin Xingtu creator audience](https://okdata.online/apis/douyin/xingtu/creators/audience/get/) `douyin.xingtu.creators.audience.get`: $0.005 per call
- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`: $0.045 per call · about 20 creators per page
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`: $0.045 per call
- [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`: $0.045 per call
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`: $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`: $0.016 per call
- [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/) `bilibili.huahuo.creators.rankings`: $0.016 per call · about 50 creators per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How much do Bilibili creators charge? Huahuo rate cards in 7 categories (December 2026)](https://okdata.online/answers/bilibili-creator-rates-2026/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Is there an API for Xiaohongshu PGY (Pugongying) creator data and rates?](https://okdata.online/answers/xiaohongshu-pgy-creator-data-api/)
- [How much do Douyin and Xiaohongshu influencers charge? List prices in 11 categories (November 2026)](https://okdata.online/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [Douyin Xingtu or Xiaohongshu PGY: which creator data do I need?](https://okdata.online/answers/xingtu-vs-pgy-creator-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-12-12): 

- https://www.ciw.news/p/chinese-influencer-platforms
- https://www.hicom-asia.com/kol-marketing-in-china/

Updated 2026-12-12
