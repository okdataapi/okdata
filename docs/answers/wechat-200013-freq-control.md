Canonical page: https://okdata.online/answers/wechat-200013-freq-control/

# How do I get past WeChat's 200013 freq control error when fetching Official Account articles?

> Error 200013 (freq control) means WeChat throttled the backend account your scraper logs in with. What causes it and how to fetch Official Account articles without it.

**Short answer: **200013 is WeChat throttling the Official Account backend login your tool uses, so slowing down or rotating accounts only delays it. Fetching through an API key keeps your own account out of the picture: okdata's Official Account article history costs $0.028 per page of 10, and backfilling 40 accounts of 300 articles each takes 1,200 calls, $33.60.

You start a backfill of 40 Official Accounts, it runs fine for twenty minutes, and then every request answers `ret=200013, freq control`. From then on nothing works until the next day. The fix that lasts is to stop sending those requests from your own WeChat account. Through [Official Account article history](/apis/wechat_mp/accounts/articles/list/) you page through each account's articles with an API key; there is no backend login on your side for WeChat to throttle.

## What 200013 actually means

Scrapers that read article lists from mp.weixin.qq.com sign in with an Official Account you own and call the backend's article search as that account. WeChat counts those calls per account. Past a threshold it returns 200013 and blocks that function for hours. Changing your IP doesn't help because the limit sits on the account. The usual workarounds, longer sleeps between requests and several backend accounts in rotation, make a backfill take days and add more logins that expire.

## The backfill, rewritten

Each history call returns 10 articles and a cursor for the next page. Pace calls to the rate limit of your key and retry the errors that say they can be retried:

```python
import os, time, uuid, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    key = str(uuid.uuid4())  # same key on every retry: never pay twice
    for _ in range(5):
        r = requests.get(API + path, params=params, timeout=90,
                         headers={**H, "Idempotency-Key": key})
        body = r.json()
        if body["code"] == "ok":
            return body
        if body.get("retry") in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 5)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']}")
    raise RuntimeError("gave up after 5 tries")

def history(gh):
    cursor = None
    while True:
        body = call("/v1/wechat_mp/list/account_articles", id=gh, **({"cursor": cursor} if cursor else {}))
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]
```

## What a backfill costs

| Job | Calls | Cost |
|---|---|---|
| 1 account, 300 articles, list only | 30 | $0.84 |
| 40 accounts, 300 articles each, list only | 1,200 | $33.60 |
| Same, plus full text of 2,000 of them | 1,200 + 2,000 | $77.60 |

Busy and timeout answers that reached the platform are charged like any call, and each retry in the loop above is a new call, so leave room in the budget for them. Full text comes from [article detail](/apis/wechat_mp/articles/get/).

## Limits that still apply

- Your key has its own rate limit. Going over it returns `rate_limited` with a wait time; the `X-RateLimit-Remaining` header tells you how close you are. The [error reference](/docs/errors/) lists every code.
- If the platform is busy you get `busy`; retry shortly. It is charged once if the call reached the source.
- Only public articles. Reads and likes are usually not included in the article list; [article stats](/apis/wechat_mp/articles/metrics/) returns them one article at a time, $0.045 each.

## If you'd rather keep scraping yourself

Space requests several seconds apart, keep each backend account's daily volume modest, and stop for the day on the first 200013 instead of pushing on, which tends to lengthen the block. That works for a single account you archive slowly. For your own account, WeChat's official API returns your published articles without going through the backend search at all. For dozens of accounts on a deadline, an API is the quicker road; see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How many fewer reads do the second and later articles in a WeChat push get?](https://okdata.online/answers/wechat-headline-vs-secondary-article-reads/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/rachelos/we-mp-rss/issues/469
- https://github.com/wnma3mz/wechat_articles_spider/issues/12

Updated 2026-11-12
