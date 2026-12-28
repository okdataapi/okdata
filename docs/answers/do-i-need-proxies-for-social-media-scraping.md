Canonical page: https://okdata.online/answers/do-i-need-proxies-for-social-media-scraping/

# Do I need residential proxies to scrape Douyin or TikTok, and what do they cost?

> Why Douyin and TikTok scrapers end up on residential proxies, how per-GB pricing becomes a cost per 1,000 results, and the per-call cost with no proxy at all.

**Short answer: **If you scrape Douyin or TikTok yourself at any real volume, almost certainly yes, because server IPs get blocked quickly and residential traffic is sold by the gigabyte. Through okdata you need no proxy: 1,000 TikTok videos from search cost $0.085, 1,000 Douyin videos $3.146, and 1,000 Douyin comments $0.125.

The pattern repeats on every forum. A scraper works on a laptop, moves to a cloud server, and starts getting captchas, empty responses or blocks within hours. Datacenter IP ranges are easy for platforms to recognise. The usual next step is a residential proxy pool, and then a thread like [this one on V2EX, asking for a proxy setup because the cost is too high](https://www.v2ex.com/t/1076743).

## How proxy pricing turns into cost per result

Residential proxies are sold mostly by traffic: proxy providers list most plans per GB. To compare that with an API, work out:

cost per 1,000 results = (GB transferred per 1,000 results ÷ success rate) × price per GB

Three things make the real number worse than the first estimate:

- **Page weight.** A headless browser on a video feed pulls images and previews you never use; you pay for all of it.
- **Failures.** Blocked and captcha pages still cost traffic. At a 70% success rate you pay for every page about 1.4 times.
- **Rotation logic.** Expired IPs mid-run need retry code; users of open-source crawlers have asked about exactly that, proxies that expire with no retry.

Then add the server, the accounts and the hours spent tuning it.

## The same data with no proxy

| Data | Endpoint | Per call | 1,000 items |
|---|---|---|---|
| TikTok videos by keyword | [TikTok video search](/apis/tiktok/videos/search/) | $0.0025 | $0.085 |
| TikTok comments | [TikTok video comments](/apis/tiktok/videos/comments/list/) | $0.0025 | $0.05 |
| Douyin videos by keyword | [Douyin video search](/apis/douyin/videos/search/) | $0.022 | $3.146 |
| Douyin comments | [Douyin video comments](/apis/douyin/videos/comments/list/) | $0.0025 | $0.125 |

Your server talks to one HTTPS endpoint with a key. Blocks, captchas and IP rotation are not yours to handle, and our retries behind a call do not multiply its price: one call is one charge, even when the platform fails.

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=camping gear' --data-urlencode 'sort=latest'
```

## When a proxy pool still makes sense

If you collect millions of pages a month, need pages this catalog does not cover, or already run a crawling team, your own proxies can come out cheaper per page. Measure the success rate over a week before committing, since that number moves the total most. For smaller, steady jobs such as [trend research](/solutions/trend-research/), per-call pricing with nothing to rotate is usually the cheaper side.

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/1076743

Updated 2026-11-12
