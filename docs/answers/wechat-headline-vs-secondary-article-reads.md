Canonical page: https://okdata.online/answers/wechat-headline-vs-secondary-article-reads/

# How many fewer reads do the second and later articles in a WeChat push get?

> Real read counts for every slot of three pushes from one large WeChat Official Account: where the drop happens, why it matters for ad buys and benchmarks, and how to measure any account by API.

**Short answer: **A lot, and most of it after slot 2. In three pushes from 36Kr on 27 November 2026, every headline had 94,000 to 100,000+ reads, slot 2 had 26,000 to 67,000, and slot 4 had 1,400 to 3,300, roughly 30 to 67 times fewer than the headline. To measure any account, list its articles with [okdata's Official Account article history](/apis/wechat_mp/accounts/articles/list/) and fetch each article's reads with [article stats](/apis/wechat_mp/articles/metrics/): one push of five articles costs $0.253.

A WeChat Official Account sends its articles in pushes: one headline with a large cover, then up to seven secondary articles below it in the same message. If you buy sponsored content in China, or benchmark a competitor's account from abroad, the slot matters more than almost anything else: a quote for "an article on account X" means very different reach depending on where it sits.

We measured it on one large account instead of guessing.

## A real run: three pushes from 36Kr

On 28 November 2026 we listed the latest articles of 36Kr (36氪, a large tech and business account) with [Official Account article history](/apis/wechat_mp/accounts/articles/list/), then fetched reads, likes and shares for every article in its three pushes of 27 November with [article stats](/apis/wechat_mp/articles/metrics/). Times are Beijing time; numbers were taken about 12 to 28 hours after each push.

| Slot | 08:0x push | 16:2x push | 22:28 push |
|---|---|---|---|
| 1 (headline) | 94,493 | 100,000+ | 100,000+ |
| 2 | 26,046 | 66,678 | 49,454 |
| 3 | 1,460 | 2,415 | 35,488 |
| 4 | 3,261 | 1,408 | 1,489 |
| 5 | — | — | 1,526 |

What it shows:

- **The cliff is after slot 2, sometimes slot 3.** Slots 1 and 2 carried every push. Slot 3 held up only once (a robotics story at 35,488); in the other two pushes it fell to 1,460 and 2,415.
- **Slot 4 and below sit near the same floor.** All four articles in slot 4 or 5 had between 1,408 and 3,261 reads, whatever the topic. The 22:28 push put "Musk gives away 120 billion" in slot 4; it got 1,489 reads against 100,000+ for the headline.
- **Shares follow reads, not titles.** The headlines were shared 600 to 1,343 times; slot 4 articles 20 to 77 times.
- **100,000+ is a floor.** WeChat stops counting publicly at 10万+, so two headlines come back as 100001. The real gap to slot 4 is at least 67 times.

One account on one day is not a law, but it is the pattern to check before you pay a secondary-slot price that was quoted from headline numbers.

## Measure any account

```bash
# 1. The latest articles with their links (slot is the idx= value in each link)
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=wow36kr"

# 2. Reads, likes and shares of one article
curl -G "https://api.okdata.online/v1/wechat_mp/metrics/article" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://mp.weixin.qq.com/s?__biz=...&mid=...&idx=4&sn=..."
```

Group the articles by push (same publish time) and by `idx`, then compare slot with slot. If you also want the text of each article, for example to see what the account chooses to lead with, [article detail](/apis/wechat_mp/articles/get/) returns it by link. The open-source [wechat-article-export](https://github.com/okdataapi/wechat-article-export) script does all of this and writes Markdown plus a CSV with the numbers.

From Claude, Cursor or any MCP client connected to the [okdata MCP server](/mcp/), you can ask: "For 36Kr's last five pushes, give me average reads by slot."

## Things to keep in mind

- **Reads are snapshots.** They keep growing for days. Compare articles of a similar age.
- **Big and small accounts differ.** A small account may have one article per push, or a flatter curve. Measure the account you are buying, not a typical one.
- **Use slot 1 for account benchmarks.** Mixing slots makes an account look weaker than its headline reach; comparing headlines with headlines is fairer.

## What it costs

One push of five articles: $0.253. Ten recent pushes of one account, about 40 articles: $1.856. New accounts usually get $0.20 of trial credit, enough to measure a push or two.

## Endpoints used

- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [How do I get past WeChat's 200013 freq control error when fetching Official Account articles?](https://okdata.online/answers/wechat-200013-freq-control/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/okdataapi/wechat-article-export

Updated 2026-11-28
