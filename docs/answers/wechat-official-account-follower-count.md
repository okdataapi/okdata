Canonical page: https://okdata.online/answers/wechat-official-account-follower-count/

# How can I find out how many followers a WeChat Official Account has?

> WeChat never shows another account's follower count. What you can get instead for a WeChat Official Account: an estimate, headline reads and posting rate, by API.

**Short answer: **WeChat shows the exact follower count only to the account owner. okdata's Official Account search returns an estimated follower number from a third-party database, plus average headline reads and likes and articles per week with view=full; it is charged per account returned, $0.064 each. Treat the follower figure as a rough size and headline reads as the stronger signal.

A media buyer is quoted a price for a placement on an account that says it has 300,000 followers. There is no page in WeChat where you can check that: the follower count lives in the account's own backend and nobody else can see it. What you can check is how the account performs in public. [Official Account search](/apis/wechat_mp/accounts/search/) returns, for each matching account, an estimated follower count and, with `view=full`, the average reads and likes of its headline articles and how many articles it publishes a week.

## What you get, and how much to trust it

| Field | What it is | How to use it |
|---|---|---|
| `followers` | Estimate from a third-party database, not WeChat's number; `ext.followers_note` says so | Size band only: 10k, 100k, 1M |
| `ext.avg_top_read` | Average reads of recent headline articles | The best public signal of reach |
| `ext.avg_top_likes` | Average likes of those headlines | Engagement, compared with reads |
| `ext.articles_per_week` | Publishing rate | Is the account active? |
| `ext.last_published_at` | Last publish time | Has it gone quiet? |
| `ext.owner` | The registered owner, when listed | Who you are really dealing with |

Headline reads are what an advertiser buys, so they matter more than the follower figure. An account that claims 300,000 followers and averages 2,000 headline reads has either inflated its count or lost its audience.

## Check one account

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=the exact account name" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=id,name,followers,ext.avg_top_read,ext.avg_top_likes,ext.articles_per_week,ext.owner"
```

## Cost

Search is charged per account returned: $0.064 each, at most $0.64 per call. An exact name usually returns one or two accounts. To verify the averages against real articles, one [article history](/apis/wechat_mp/accounts/articles/list/) call lists the last 10 articles for $0.022. The list usually has no reads, so check each article you care about with [article stats](/apis/wechat_mp/articles/metrics/), $0.035 per article; the headlines are the ones to compare with `ext.avg_top_read`.

| Check | Calls | Cost, at most |
|---|---|---|
| 1 account, estimate and averages | 1 search | $0.64 |
| Same, plus last 30 articles' reads | 1 search + 3 history + 30 stats | $1.756 |

## Caveats

- The estimate is approximate and can be null when there is no figure for an account. Never quote it to a client as the real number.
- Bio, verification and post count are not part of the search result; those fields are null and `meta.unavailable` lists them.
- Some accounts publish rarely but get high reads per piece. Look at reads per article, not volume.

## Better sources when you can get them

The account owner can export the real follower count and its trend from the backend; asking for a screenshot before a deal is normal and free. WeChat's official advertising marketplace for Official Account placements shows backend-verified data for the accounts listed there. Subscription dashboards that rank Official Accounts publish their own estimates across many accounts. Use the API for a fast first pass over a long list; see [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.022 per call · about 10 articles per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.035 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I find WeChat Official Accounts in a niche to advertise with?](https://okdata.online/answers/find-wechat-official-accounts-by-topic/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss keeps asking me to rescan the QR code. How do I keep a WeChat feed running?](https://okdata.online/answers/wechat-mp-login-expired-keep-feed-running/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.woshipm.com/marketing/3252699.html

Updated 2026-11-12
