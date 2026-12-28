Canonical page: https://okdata.online/answers/xiaohongshu-vs-douyin-influencer-cost-per-view/

# Are Xiaohongshu influencers cheaper than Douyin influencers per view?

> Xiaohongshu creators quote far lower rates than Douyin's, but per 1,000 views the order can flip. A real run on 80 snack creators from Xingtu and PGY, with the method and cost.

**Short answer: **Not always: compare the rate divided by the creator's usual views, not the rate. okdata searches Xingtu (Douyin) and PGY (Xiaohongshu) and returns each creator's rates in yuan and median views, so you can work out the price per 1,000 views. For 40 snack creators on each, the median Xiaohongshu rate was ¥300 against ¥7,250 on Douyin, but per 1,000 views Xiaohongshu came to ¥3,286 and Douyin to ¥279. Both searches, two pages each, cost $0.10.

Brands planning a China launch often hear that Xiaohongshu (RedNote) is the cheap place to start with influencers: rates of a few hundred yuan, against thousands on Douyin. The quoted rate is real, but it isn't what you're buying. You're buying views, and the two platforms' creators get very different numbers of them.

## What to compare

Both official creator marketplaces publish what you need:

| Marketplace | Endpoint | Gives you | Price |
|---|---|---|---|
| Xingtu (星图), Douyin | [Xingtu creator search](/apis/douyin/xingtu/creators/search/) | followers, rates in yuan, median video plays | $0.005 |
| PGY (蒲公英), Xiaohongshu | [PGY creator search](/apis/xiaohongshu/pgy/creators/search/) | followers, rates in yuan, median note reads | $0.045 |

Divide each creator's cheapest rate by their median views and multiply by 1,000: that's what one sponsored post costs per 1,000 views, if it does as well as their usual posts.

## Real run: 80 snack creators, December 5, 2026

We searched both marketplaces for 零食 (snacks), two pages each, 40 creators per platform, with the open-source [china-kol-finder](https://github.com/okdataapi/china-kol-finder) script. Four calls, $0.10.

| Median of 40 creators | Xiaohongshu (PGY) | Douyin (Xingtu) |
|---|---|---|
| Followers | 8,607 | 319,051 |
| Cheapest rate | ¥300 | ¥7,250 |
| Views per post | 91 reads | 15,926 plays |
| Rate per 1,000 views | ¥3,286 | ¥279 |

The cheap Xiaohongshu rates came with very few reads, so per 1,000 views they cost about 12 times more than Douyin's. Within Douyin, the 6 creators with over a million followers came to a median of ¥126 per 1,000 plays, against ¥528 for the 27 creators with 100,000 to a million.

Two caveats. The searches returned different kinds of creators: most Xiaohongshu results were accounts with a few thousand followers, so this isn't a verdict on the platform. And a Xiaohongshu read and a Douyin play aren't the same thing: people read notes to decide what to buy, and many brands pay more per view for that. The point is to make the comparison on views, then decide what a view is worth to you.

## Doing it for your category

```bash
git clone https://github.com/okdataapi/china-kol-finder
cd china-kol-finder
export OKDATA_API_KEY=your_key
python3 kolfinder.py --query 护肤 --pages 2 --cny-per-usd 7.1
```

It writes a CSV with each creator's followers, median views, cheapest rate and rate per 1,000 views (in US dollars too with `--cny-per-usd`), sorted cheapest first. Use `--followers 100k-1m` to compare like with like, and Chinese category words for the best matches.

New accounts usually get $0.20 of free credit, which covers this search several times.

## Endpoints used

- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page
- [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`: $0.045 per call · about 20 creators per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [How much do Douyin and Xiaohongshu influencers charge? List prices in 11 categories (November 2026)](https://okdata.online/answers/douyin-xiaohongshu-influencer-rates-2026/)
- [Douyin Xingtu or Xiaohongshu PGY: which creator data do I need?](https://okdata.online/answers/xingtu-vs-pgy-creator-data/)
- [How do I shortlist creators by follower range and price on Douyin and Xiaohongshu?](https://okdata.online/answers/creator-shortlist-followers-price/)
- [Can an AI agent shortlist Xiaohongshu or Douyin creators for a campaign?](https://okdata.online/answers/ai-agent-creator-shortlist/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-12-05): 

- https://okdata.online/answers/creator-shortlist-followers-price/

Updated 2026-12-05
