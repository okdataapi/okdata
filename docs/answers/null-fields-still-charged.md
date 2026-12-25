Canonical page: https://okdata.online/answers/null-fields-still-charged/

# Why are some fields empty in my social data API results, and do I still pay?

> Why views, shares or likes come back null for Weibo, TikTok or WeChat articles, how meta.unavailable explains each one, and why such a call is still billed.

**Short answer: **A field is empty when the platform does not show that number publicly, or when the endpoint cannot fetch it yet; on okdata every response names those fields and says which of the two reasons applies. The call itself succeeded, so it is billed normally, for example $0.0025 for a Weibo search page. Make one test call and read that list before you build a report around a metric.

A report template has a column for shares, and half the rows are empty. Before blaming the data, check why. Users of scraper tools report missing data all the time, and the cause is usually one of two things, both of which okdata states in every response.

## The two reasons

`meta.unavailable` maps each null field to a reason:

- **`platform`**: the platform does not show this number publicly, to anyone. No API can return it. Weibo does not show shares or saves the way Douyin does, and TikTok posts have no title.
- **`capability`**: the platform shows it somewhere, but this endpoint cannot fetch it yet. This can change. Read counts on WeChat articles are an example to check for.

Every platform's posts, accounts and comments share the same field names, so a missing number is null, never a missing key that breaks your parser.

```bash
curl -s -G "https://api.okdata.online/v1/weibo/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=新品发布' | jq '.meta.unavailable'
# e.g. {"metrics.shares": "platform", "metrics.favorites": "platform", "title": "platform"}
```

## Is it billed?

Yes. The call completed and returned the data the platform makes available. Prices are per call, not per field:

| Endpoint | Price |
|---|---|
| [Weibo post search](/apis/weibo/posts/search/) | $0.0025 a page |
| [TikTok video detail](/apis/tiktok/videos/get/) | $0.0025 a video |
| [Official Account article detail](/apis/wechat_mp/articles/get/) | $0.022 an article |

Errors that reached the platform are billed the same way: a post that does not exist (`not_found`) or a read that fails at the source (`fetch_failed`) costs the call price. Only calls stopped before reaching the platform, such as bad parameters, are free.

## Avoid paying for numbers you will not get

1. Before a big job, make one call and read `meta.unavailable`. If the metric your report depends on is listed, change the report or the platform, not the volume.
2. Read the endpoint page: it lists the fields each endpoint returns.
3. Agents connected over [MCP](/mcp/) can call `describe` for free to see the fields before calling.
4. Use `fields=` to drop columns you do not need. It saves tokens when a model reads the output, though not money.

## When another source is the answer

If a number is `platform`, only the account owner sees it, in the platform's own dashboard. For your own accounts, that is the place to look. For other accounts, pick metrics every platform shows publicly, such as likes and comment counts, and compare those. See [content research](/solutions/content-research/) for a cross-platform comparison built that way.

## Endpoints used

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

- [okdata docs: Requests and responses (meta.unavailable)](https://okdata.online/docs/requests/) (read 2026-11-12)
- [okdata docs: Billing (what costs nothing)](https://okdata.online/docs/billing/) (read 2026-11-12)

Updated 2026-11-12
