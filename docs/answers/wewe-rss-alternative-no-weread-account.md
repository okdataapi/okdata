Canonical page: https://okdata.online/answers/wewe-rss-alternative-no-weread-account/

# Is there a wewe-rss alternative that doesn't need a WeChat Reading account?

> Your wewe-rss feeds stall when the WeChat Reading account is blocked or logged out. How to follow Official Accounts with an API key instead, with cost and code.

**Short answer: **Yes. Replace the WeChat Reading account with an API call: look up each Official Account once, then pull its 10 newest articles with okdata's Official Account article history at $0.022 per call. Thirty accounts checked once a day come to $19.80 a month, and there is no login to expire or account to get blocked.

If your wewe-rss feeds keep going quiet because the WeChat Reading account is in the penalty box again, or every refresh fails with a 401 until someone scans a QR code, the weak point is the account, not the feed. Swap the account for an API key and the feed keeps the same shape: for each Official Account you follow, [Official Account article history](/apis/wechat_mp/accounts/articles/list/) returns the 10 newest articles with title, link, summary and publish time. Nobody logs in, so nothing expires overnight.

## Why the reading account gets blocked

wewe-rss reads Official Account updates through WeChat Reading. Every feed refresh is a request made by that one account. Refresh 40 feeds every hour and WeChat Reading starts pausing the account for the rest of the day; leave it alone for a while and the login lapses. Adding more reading accounts spreads the load, but it also gives you more logins to babysit.

## The same feeds, without the account

1. **Get each account's ID once.** [Official Account search](/apis/wechat_mp/accounts/search/) takes the account name and returns its original ID (gh_…). Feed IDs from wewe-rss don't carry over, so store the gh_ ID next to each feed.
2. **Check for new articles on a schedule.** One history call per account returns its latest page. Compare links with what you saw last time and keep the new ones.
3. **Publish them however you like.** Write them into an RSS file, a database, or a chat webhook.

## What it costs

| Setup | Calls a month | Cost a month |
|---|---|---|
| 30 accounts, checked once a day | 900 | $19.80 |
| 30 accounts, checked 3 times a day | 2,700 | $59.40 |
| Looking up the 30 IDs, one time | 30 searches | at most $19.20 |

Search is charged per account returned ($0.064 each, never more than $0.64 a call), so searching the exact account name keeps it cheap.

## A minimal poller

```python
import json, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
FEEDS = ["gh_363b924965e9"]  # original IDs from Official Account search
seen = set(json.load(open("seen.json"))) if os.path.exists("seen.json") else set()

for gh in FEEDS:
    body = requests.get(API + "/v1/wechat_mp/list/account_articles",
                        headers=H, params={"id": gh}, timeout=60).json()
    if body["code"] != "ok":
        print(gh, body["code"], body["message"])
        continue
    for a in body["data"]["items"]:
        if a["url"] not in seen:
            seen.add(a["url"])
            print(a["published_at"], a["title"], a["url"])

json.dump(sorted(seen), open("seen.json", "w"))
```

## Things to know before you switch

- A daily check only needs the first page. Paging further back costs one call per page.
- Reads and likes are usually not included in the list; they come back null and the response lists them under `meta.unavailable`. A feed rarely needs them, and [article stats](/apis/wechat_mp/articles/metrics/) returns them per article for $0.035 when it does.
- Full article text is a separate call, [article detail](/apis/wechat_mp/articles/get/) at $0.022. Most RSS readers only need the link and summary.
- Only public, published articles come back. Deleted ones simply drop out.

## When wewe-rss is still the better choice

For three or four feeds you read yourself, wewe-rss is free and self-hosted, and refreshing less often keeps the reading account out of trouble most of the time. If you only care about one account and it is yours, WeChat's own API lists your published articles at no cost. The API route pays off once you follow dozens of accounts or the feed feeds something that must not stop, such as a [competitor monitoring](/solutions/competitor-monitoring/) digest. Every price is on the [pricing page](/pricing/).

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.022 per call · about 10 articles per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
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

- https://github.com/cooderl/wewe-rss/issues/458
- https://github.com/cooderl/wewe-rss/issues/211

Updated 2026-11-12
