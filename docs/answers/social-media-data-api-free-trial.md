Canonical page: https://okdata.online/answers/social-media-data-api-free-trial/

# Is there a free trial for a social media data API so I can test before paying?

> Testing a social data API before paying: what a new account's trial credit covers for TikTok, Douyin, X and Weibo, what is free with no key at all, and other free tiers.

**Short answer: **Yes. New okdata accounts usually start with $0.20 of real balance, so test calls return real data from the platforms. A first test of one Douyin and one Weibo hot list, ten TikTok searches and twenty X profiles costs $0.10. Browsing the catalog, prices and fields costs nothing and needs no key, and calls refused for bad parameters never use the credit.

The point of a trial is to answer one question before spending money: does the data actually help with my job? That means real responses, from real platforms, for your own keywords, not a sandbox with sample data.

## Free with no key at all

- The catalog of all 1408 endpoints with parameters, fields and prices: `https://api.okdata.online/v1/catalog`.
- The service status: `https://api.okdata.online/v1/catalog/status`.
- The MCP tools `find` and `describe` at https://api.okdata.online/mcp, which let an agent look up endpoints and prices before spending anything. See the [MCP guide](/mcp/).

## What the trial credit covers

New accounts usually get $0.20. A sensible first test across four platforms:

| Test | Endpoint | Calls | Cost |
|---|---|---|---|
| Today's Douyin hot list | [Douyin hot search board](/apis/douyin/trends/list/) | 1 | $0.0025 |
| Today's Weibo hot list | [Weibo hot search](/apis/weibo/trends/list/) | 1 | $0.0025 |
| Your keyword on TikTok, ten pages | [TikTok video search](/apis/tiktok/videos/search/) | 10 | $0.025 |
| Twenty X accounts you follow | [X account profile](/apis/x/users/get/) | 20 | $0.07 |
| Total | | 32 | $0.10 |

A typo in a parameter is refused before the call reaches the platform, so it does not eat the credit. An empty or failed answer that did reach one is charged like any call.

```bash
curl -s "https://api.okdata.online/v1/douyin/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  | jq '{first: .data.items[0], cost: .meta.billing.amount, left: .meta.billing.balance_after}'
```

While an account runs on trial credit, its key may have a lower rate limit than after a top-up; `GET https://api.okdata.online/v1/account` shows yours. When the credit runs out, calls return `insufficient_balance`, free, until you top up with Alipay, WeChat Pay or a card.

## Other free options worth knowing

- **YouTube Data API.** Free within its [default daily quota](https://developers.google.com/youtube/v3/getting-started), if YouTube is all you need.
- **X API.** Prepaid pay-per-use credits; X offers [promotional credits on a first purchase](https://docs.x.com/x-api/getting-started/free-credits).
- **Scraping platforms.** Some that bill compute include a small monthly allowance on a free plan, usually enough to try a scraper or two.
- **Open-source tools.** Free to run, if you have the accounts and time to set them up.

When the test answers your question, the [pricing page](/pricing/) has the cost of scaling it up.

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [X account profile](https://okdata.online/apis/x/users/get/) `x.users.get`: $0.0035 per account · at most $0.35 per call
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

- [X API: free credits](https://docs.x.com/x-api/getting-started/free-credits) (read 2026-11-12)
- [YouTube Data API: Getting started (quota usage)](https://developers.google.com/youtube/v3/getting-started) (read 2026-11-12)
- [okdata docs: Billing (trial credit)](https://okdata.online/docs/billing/) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://docs.x.com/x-api/getting-started/free-credits

Updated 2026-11-12
