Canonical page: https://okdata.online/answers/wechat-official-account-api-price/

# How much does a WeChat Official Account article API cost?

> What WeChat Official Account articles cost through an API, per call and per 1,000 (lists, read counts, full text), next to what WeChat's own free API allows, with worked examples.

**Short answer: **Four prices on okdata: account search is $0.064 per account returned (at most $0.64 a call), an article-history page of 10 is $0.028, one article's reads, likes and other counts are $0.045, and one article's full text is $0.022. Listing 1,000 articles costs $2.80; the list usually has no reads or likes, so their numbers add $45.00 and their full text $22.00. WeChat's own API is free but returns only your own account's articles, up to 20 per call.

You pay per call, and most WeChat jobs use four calls. Finding an account, listing its articles, getting an article's reads and likes, and reading its full text each have one price, and the bill for any job is those four multiplied out. There is no monthly plan.

## The four prices

| What | Endpoint | Price | Per 1,000 |
|---|---|---|---|
| Find accounts by name or keyword | [Official Account search](/apis/wechat_mp/accounts/search/) | $0.064 per account returned, at most $0.64 a call | $64.00 per 1,000 accounts |
| List an account's articles, 10 a page | [Article history](/apis/wechat_mp/accounts/articles/list/) | $0.028 per page | $2.80 per 1,000 articles listed |
| Reads, likes, 在看, shares, saves and comments of one article | [Article stats](/apis/wechat_mp/articles/metrics/) | $0.045 per article | $45.00 per 1,000 articles |
| Full text of one article | [Article detail](/apis/wechat_mp/articles/get/) | $0.022 per article | $22.00 per 1,000 articles |

The list carries title, link, summary and publish time, but reads and likes are usually not included in it; those take one stats call per article. Many jobs need neither the numbers nor the full text.

## 1,000 articles: WeChat's own API against okdata

| Job | WeChat's own API | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| List published articles | Free, but only your own account's: 1 to 20 per call, 100 calls a day on a new account; a subscription account must be verified | $0.028 | 10 (titles, links, times) | $2.80 |
| Full text | Your own articles only | $0.022 | 1 | $22.00 |
| Reads and likes | Your own articles, verified accounts only, one day per query, data from 1 November 2025 | $0.045 | 1 | $45.00 |

WeChat's figures come from its developer docs, read on 18 December 2026: the published-list call (`freepublish_batchget`) returns only the calling account's own articles, and since July 2025 personal and unverified accounts have lost access to it. The [limits page](/answers/wechat-mp-api-limits/) lists every daily quota. Our run listed one large news account and got a full page of 10. A list plus full text for 1,000 articles comes to $24.80.

Other kinds of service bill differently:

| Kind of service | How it bills | Cost of 1,000 articles | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; a list request returns one page | Price per call ÷ articles per page × 1,000, plus any per-article charge for text or reads | Whether the list includes reads, or each article needs its own call |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls or articles | Monthly fee ÷ the articles the allowance covers × 1,000 | Usage below the allowance raises the real price per article |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Whether full text and read counts are separate results |

## What typical jobs cost

| Job | Calls | Cost |
|---|---|---|
| One account's newest 20 articles with full text | 1 search + 2 lists + 20 details | $1.136 |
| 10 competitors checked daily for 30 days, list only | 300 lists | $8.40 |
| Knowledge base of 1,000 articles | 100 lists + 1,000 details | $24.80 |
| Reads of the last 50 articles on 20 accounts | 100 lists + 1,000 stats | $47.80 |
| Same, headlines only (say 15 per account) | 100 lists + 300 stats | $16.30 |

Search costs in the first row assume a full page of results; searching an exact name usually returns fewer accounts and costs less. Reads are the expensive part of any comparison: the numbers of 1,000 articles take 1,000 calls, against 100 to list them. Checking only the headline of each push (`ext.position` 1 with `view=full`), or only the last 10 articles per account, usually tells you as much.

## Check the price before you spend

```bash
# The live price list, no key needed
curl -s "https://okdata.online/prices.json"

# Every response states what it cost in meta.billing.amount
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=gh_363b924965e9"
```

## Free lookups

The MCP `find` and `describe` tools and the [price list](/pricing/) cost nothing, so you can check a price before any call. New accounts usually get $0.20 of trial credit; on a balance that small, account search returns fewer accounts per page than a full one. Top-ups take Alipay, WeChat Pay or card.

## How it compares

If the account is yours, WeChat's official API is free and gives you more, including exact analytics. Self-hosted tools such as wewe-rss or we-mp-rss cost nothing in fees but need a WeChat login kept alive, and your time when it breaks. WeChat calls are among the priciest in the catalog; Bilibili and Weibo calls cost much less, see the [pricing page](/pricing/). For recurring monitoring patterns, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [Is there an MCP server for WeChat Official Account articles?](https://okdata.online/answers/wechat-official-account-mcp-server/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

- [微信开放文档: 获取已发布的消息列表 (freepublish_batchget)](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (read 2026-12-18)
- [微信开放文档: 接口调用额度说明](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html) (read 2026-12-18)
- [微信开放文档: 获取发表内容每日阅读数据 (getarticleread)](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) (read 2026-12-18)

Where people asked this (read 2026-11-12): 

- https://github.com/FredWe/issue-blog/issues/100

Updated 2026-12-18
