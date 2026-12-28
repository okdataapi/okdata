Canonical page: https://okdata.online/answers/wechat-article-read-count-api/

# Is there an API for WeChat article read counts and likes?

> WeChat article read counts by API: what WeChat's official analytics API and a third-party API each give you, which endpoint carries reads and likes, snapshots, cost and code.

**Short answer: **Yes, one article at a time. With an article's link, okdata's Official Account article stats returns its reads, likes, recommends (在看), shares, saves and comments for $0.045. Article history lists an account's articles with titles, links and dates, 10 per call at $0.028, but reads and likes are usually not included in the list, so the last 30 articles of one account with their numbers take 3 list calls and 30 stats calls, $1.434. Article detail returns text, not numbers. For an account-level benchmark, account search with view=full adds average headline reads and likes. For your own account, WeChat's official data analytics API is more complete, but it only covers accounts you manage, and its numbers arrive the next day.

Before you pay a WeChat account for a placement, you want to see how its last 30 articles actually performed. The old ways to get reads and likes involve capturing your phone's traffic for a `key` and `appmsg_token` that expire within the hour. Here the numbers come from [Official Account article stats](/apis/wechat_mp/articles/metrics/), one call per article link. [Official Account article history](/apis/wechat_mp/accounts/articles/list/) gives you those links, 10 articles per call, but reads and likes are usually not included in the list.

## WeChat's official API or a third-party API: what each gives you

| | WeChat's official data analytics API | A third-party API (okdata) |
|---|---|---|
| Whose accounts | Only accounts you manage; a third-party platform can query one only with the owner's authorization | Any public article, from its link |
| What you need | A verified Official Account developer setup and that account's own access_token; the newer published-article detail endpoint only serves accounts verified as a company | An API key; the account owner is not involved |
| Numbers | Reads, shares, recommends (在看), likes, comments and saves, plus completion rate, average reading time and traffic sources | Reads, likes, recommends, shares, saves and comments at the moment of the call; reads above 100,000 show as 10万+ |
| When | The next day (the docs say to query the previous day after 8 a.m.), one day per request, each article tracked for 30 days after publishing | A snapshot when you call |
| Cost | Free | $0.045 per article |

For your own account, use the official API: its numbers are the most complete and exact, and free. For someone else's account, say before a placement or to compare with competitors, the official API has no access; ask the owner for a screenshot, or read the stats one article link at a time with a third-party API.

## Where the numbers are, and where they aren't

| Need | Endpoint | Field |
|---|---|---|
| One article's reads, likes, recommends, shares, saves and comments right now | [Article stats](/apis/wechat_mp/articles/metrics/) | `metrics.*`; recommends is `ext.recommends`, with `view=full` |
| An account's articles: link, title, date, headline slot | [Article history](/apis/wechat_mp/accounts/articles/list/) | `url`, `title`, `published_at`, `ext.position`; `metrics.views` and `metrics.likes` are usually null |
| Typical headline performance of an account | [Account search](/apis/wechat_mp/accounts/search/) with `view=full` | `ext.avg_top_read`, `ext.avg_top_likes` |
| Full text of one article | [Article detail](/apis/wechat_mp/articles/get/) | no numbers; reads and likes are null here |

So an account's record takes two steps: page through the history for the links, then call article stats for each article you want numbers for. The stats calls are most of the bill, because there is one per article. Choose what you measure: headlines (`ext.position` 1) are what an advertiser buys and what you would compare anyway, so checking only those cuts the calls to a fraction. When a rough level is enough, the account search averages give you one figure per account without any per-article calls.

## Cost

| Job | Calls | Cost |
|---|---|---|
| One article | 1 stats | $0.045 |
| Last 30 articles of one account | 3 history + 30 stats | $1.434 |
| Last 30 articles of 20 shortlisted accounts | 60 history + 600 stats | $28.68 |
| Same 20 accounts, headlines only (about 10 each) | 60 history + 200 stats | $10.68 |

## Pull the numbers

```bash
# 1. The links, 10 per call, with the headline slot
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=gh_363b924965e9" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=title,url,published_at,ext.position"

# 2. The numbers of one article, by its link
curl -G "https://api.okdata.online/v1/wechat_mp/metrics/article" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667044935&idx=1&sn=05212d520417484f4402bdad73f527ec" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=metrics.views,metrics.likes,metrics.shares,metrics.comments,ext.recommends"
```

`ext.position` separates the headline (1) from secondary slots. Compare headlines with headlines: secondary slots get a fraction of the reads by design.

## How to read them

- **They are snapshots.** Reads keep growing for days after publishing. Compare articles at a similar age, or note the fetch time next to each number.
- **Null in the list is not zero.** The history list usually returns `metrics.views` and `metrics.likes` as null, and `meta.unavailable` names them. Take the numbers from article stats.
- **10万+.** WeChat shows reads past 100,000 as 10万+, so such an article comes back with 100001 reads; with `view=full`, `ext.reads_capped` is true.
- **Only public articles.** Deleted articles are gone, along with their numbers.

## Other routes

For accounts you don't own, asking the owner for a backend screenshot is standard practice before a paid placement, and it covers metrics no API sees. For a recurring view of several accounts, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I find WeChat Official Accounts in a niche to advertise with?](https://okdata.online/answers/find-wechat-official-accounts-by-topic/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss keeps asking me to rescan the QR code. How do I keep a WeChat feed running?](https://okdata.online/answers/wechat-mp-login-expired-keep-feed-running/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

- [WeChat Open Docs: data analytics API overview (数据统计接口介绍)](https://developers.weixin.qq.com/doc/subscription/guide/product/analysis_data/analysis_data.html) (read 2026-12-15)
- [WeChat Open Docs: published article detail data (获取发表内容发表详细数据)](https://developers.weixin.qq.com/doc/service/api/wedata/news/api_getarticletotaldetail) (read 2026-12-15)

Where people asked this (read 2026-11-12): 

- https://github.com/rachelos/we-mp-rss/issues/239
- https://github.com/wnma3mz/wechat_articles_spider/issues/29
- https://v2ex.com/t/447007

Updated 2026-12-22
