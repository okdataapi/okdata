Canonical page: https://okdata.online/answers/x-api-pricing-2026/

# How much does the X (Twitter) API cost in 2026?

> What the X (Twitter) API costs in 2026 under pay-per-use, what 10,000 post reads or 500 profiles come to, and a per-page route for reading public X data.

**Short answer: **Since February 2026 X sells its API pay-per-use, with no subscription: X's pricing page lists $0.005 per post read, $0.010 per user read and $0.010 per trends request. For reading public data, okdata returns a page of about 20 posts for $0.006, so 1,000 posts cost $0.30, and a profile costs $0.0035.

Say you are budgeting a small tool that reads 10,000 posts a month about your market and checks 500 creator profiles. On X's own API that is $50 for the posts and $5 for the profiles. Reading the same public data through okdata costs $3.00 for the posts (500 search pages) and $1.75 for the profiles. Which one you should pay for depends on whether you only read public data or also need to post, message and work with your own account.

## What X charges now

X launched pay-per-use pricing on 6 February 2026. You buy credits up front in the Developer Console and each request draws them down. These are the read rates on [X's pricing page](https://docs.x.com/x-api/getting-started/pricing) as of 12 November 2026:

| X API item | Price |
|---|---|
| Post read | $0.005 per post returned |
| User read | $0.010 per user returned |
| Trends | $0.010 per request |
| Your own data (Owned Reads) | $0.001 per resource |

Reads are capped at 3 million posts per monthly billing cycle; above that X points you to Enterprise. A post you already paid for is not charged again within the same UTC day. When pay-per-use launched, X kept the Basic and Pro plans for existing subscribers, but the pricing page now shows only the credit model. New paying accounts can earn up to $70 in one-time free credits.

## The same reads here

| Job | X API | okdata |
|---|---|---|
| 1,000 posts from a search | $5.00 | $0.30 |
| 500 profiles | $5.00 | $1.75 |
| One country's trends, daily for 30 days | $0.30 | $0.36 |
| One post by link | $0.005 | $0.0025 |

[X post search](/apis/x/posts/search/) is billed per page of about 20 posts, not per post.

```bash
curl -G "https://api.okdata.online/v1/x/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query="your brand" lang:en' \
  -d sort=latest
```

## When to pay X directly

- You post, reply, send DMs or manage lists. okdata is read-only.
- You read your own account's data: Owned Reads at $0.001 are hard to beat.
- You need streams, webhooks, follower lists or a contract with X itself.

okdata covers public reads only: [post search](/apis/x/posts/search/), [account posts](/apis/x/users/posts/list/), [profiles](/apis/x/users/get/), [single posts](/apis/x/posts/get/) and [trends](/apis/x/trends/list/). No X developer account is needed, and new accounts usually get $0.20 of trial credit. Full prices are on the [pricing page](/pricing/).

What 1,000 posts, replies or profiles cost by job, next to the other kinds of service, is on [the X data API comparison](/compare/x-twitter-data-apis/); the same per-1,000 view across platforms is on [the posts page](/answers/social-media-posts-cost-per-1000/).

## Endpoints used

- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/) `x.users.get`: $0.0035 per account · at most $0.35 per call
- [X trending topics](https://okdata.online/apis/x/trends/list/) `x.trends.list`: $0.012 per call · about 30 board entries per page
- [X post detail](https://okdata.online/apis/x/posts/get/) `x.posts.get`: $0.0025 per call

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [twscrape says No active accounts and my X accounts keep getting locked. What now?](https://okdata.online/answers/twscrape-no-active-accounts/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [snscrape fails on Twitter with blocked (404). Is there a working replacement?](https://okdata.online/answers/snscrape-twitter-blocked-404/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Post detail API](https://okdata.online/roles/posts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://devcommunity.x.com/t/announcing-the-launch-of-x-api-pay-per-use-pricing/256476
- https://github.com/tweepy/tweepy/issues/2130

Updated 2026-12-18
