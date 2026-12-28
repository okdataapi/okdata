Canonical page: https://okdata.online/answers/wechat-mp-api-limits/

# What are the WeChat Official Account API call limits, and can it read other accounts' articles?

> WeChat's daily API quotas for a new Official Account (2,000 access tokens, 100 calls to the published list at 20 items each), who may call them, and why none reads other accounts.

**Short answer: **WeChat caps each Official Account's API calls per day, so a new account gets 2,000 access-token requests and 100 calls to its published-articles list at up to 20 items a call, and that list only covers the calling account (or accounts that authorized your third-party platform), so no official endpoint reads another account's articles, while okdata reads any public account's article list for $0.028 a page of 10 and an article's full text for $0.022. Going over a cap returns error 45009, and a verified account can reset its counts 10 times a month. Since July 2025 personal and unverified accounts have lost access to the published-list endpoint.

If you track Chinese brands, media or competitors, their WeChat Official Accounts (公众号) are where the long-form content lives, and the natural first stop is WeChat's own API. It works for an account you run, within daily quotas and only once the account is verified. It does not work for anyone else's account. These are the numbers from WeChat's documentation, read on 18 December 2026.

## WeChat Official Account API quotas and costs, from the official docs (read 18 Dec 2026)

Daily caps for a newly registered account, from [API call quotas](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html):

| Endpoint | Calls a day | Notes |
|---|---|---|
| Get access_token | 2,000 | A token lasts 7,200 seconds and should be stored and reused; 200 for a test account |
| Publishing: get the published list | 100 | Up to 20 items a call; see who may call it below |
| Publishing: get a published article by article_id | 100 | |
| Publishing: publish | 100 | |
| Drafts: get a draft | 500 | |
| Get the follower list | 500 | 100 for a test account |
| Get a user's basic information | 5,000,000 | 500,000 for a test account |
| Mass messages | 100 | |
| Customer-service messages | 500,000 | 50,000 for a test account |

How the quota works:

- Over the cap, WeChat answers `{"errcode":45009,"errmsg":"api freq out of limit"}`.
- A verified account can reset its live counts, with 10 resets per account per month, counting resets in the admin panel and through the API.
- A third party calling on an account's behalf uses that account's own quota.
- Some caps rise when an account passes 100,000, 1 million or 10 million followers; the admin panel shows the actual numbers.
- [getApiQuota](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html) returns an endpoint's daily_limit, used and remain for the day.
- Cost: none of these API pages lists a price per call.

Who may call matters more than the quota:

- [Published list](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (freepublish_batchget): for Official Accounts, verified company accounts only; service accounts may call it. The page says personal accounts, unverified company accounts and accounts that cannot be verified lose access from July 2025. Without access it returns 48001, api unauthorized. It lists the calling account's own published items; a third-party platform can call it for accounts that authorized it.
- [Daily read data](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) (getarticleread): verified accounts only, for both account types; data is stored from 1 November 2025, and each query covers one day.

## When the official API is enough

- You manage your own account: publishing, drafts and your own articles' read data. One hundred calls of 20 items is up to 2,000 published items a day, plenty for one account.
- You run a third-party platform and clients authorize their accounts to you.
- The account belongs to a verified company. Personal and unverified accounts cannot call the published list or the read data.

What it cannot do is the common research case: the article list, full text and read counts of a competitor, a media outlet or any account that has not authorized you.

## What the same jobs cost on okdata

okdata reads public articles from any Official Account, per call, without a verified account. New accounts usually get $0.20 of trial credit.

| Job | Endpoint | Cost |
|---|---|---|
| An account's latest page of articles (title, link, publish time) | [Official Account articles](/apis/wechat_mp/accounts/articles/list/) | $0.028 for 10 articles |
| One article's full text | [Article text](/apis/wechat_mp/articles/get/) | $0.022 |
| One article's reads, likes and other counts | [Article metrics](/apis/wechat_mp/articles/metrics/) | $0.045 |
| 20 accounts, one page each, daily for 30 days | article list ×600 | $16.80 |
| 1,000 articles with full text | list ×100 + text ×1,000 | $24.80 |

On 18 December 2026 one call to the article list returned 10 articles with titles, links and publish times; the body text is a separate call. The full per-1,000 pricing is on [How much does a WeChat Official Account article API cost?](/answers/wechat-official-account-api-price/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=gh_363b924965e9
```

`id` is the account's original ID, starting with gh_. To find it, search with [Official Account search](/apis/wechat_mp/accounts/search/) or read [How do I find a WeChat Official Account's biz or original ID (gh_)?](/answers/find-wechat-official-account-id/).

## Related

- [How much does a WeChat Official Account article API cost?](/answers/wechat-official-account-api-price/)
- [Is there an API for WeChat article read counts and likes?](/answers/wechat-article-read-count-api/)
- [How do I export all articles of a WeChat Official Account without logging in?](/answers/export-wechat-official-account-articles/)
- [How do I get past WeChat's 200013 freq control error when fetching Official Account articles?](/answers/wechat-200013-freq-control/)
- [WeChat Official Account data APIs compared](/compare/wechat-official-account-data-apis/)

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How many fewer reads do the second and later articles in a WeChat push get?](https://okdata.online/answers/wechat-headline-vs-secondary-article-reads/)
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

- [WeChat Open Docs: API call quotas (接口调用额度说明)](https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html) (read 2026-12-18)
- [WeChat Open Docs: get the published message list (freepublish_batchget)](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (read 2026-12-18)
- [WeChat Open Docs: daily read data for published content (getarticleread)](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) (read 2026-12-18)
- [WeChat Open Docs: query API quota (getApiQuota)](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html) (read 2026-12-18)
- [WeChat Open Docs: get access_token](https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.html) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.weixin.qq.com/doc/subscription/guide/dev/api/limit.html
- https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html

Updated 2026-12-18
