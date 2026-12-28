Canonical page: https://okdata.online/answers/wechat-mp-login-expired-keep-feed-running/

# we-mp-rss keeps asking me to rescan the QR code. How do I keep a WeChat feed running?

> Tools like we-mp-rss log in to the WeChat Official Account backend and stop when that login expires. How to keep a WeChat article feed running with no QR scan.

**Short answer: **Take the login out of the loop: fetch each Official Account's newest articles with an API key instead of a scanned backend session. okdata's Official Account article history returns 10 articles per call at $0.028, so 15 accounts checked twice a day cost $25.20 a month, and nothing expires.

A content team following 15 industry accounts wants new articles to land in their group chat by lunchtime, every day, including the days nobody is around to scan a QR code. That is the job a scanned login can't do reliably. Fetch the article lists with an API key and the session problem goes away: [Official Account article history](/apis/wechat_mp/accounts/articles/list/) returns an account's 10 newest articles per call, and there is no QR code anywhere in the flow.

## Why the QR code keeps coming back

we-mp-rss and similar tools sign in to the Official Account backend (mp.weixin.qq.com) with an account you own, then use its search to read other accounts' article lists. That session lasts a few days. When it ends, every feed stops with a message asking you to authorize again. The same message also shows up when WeChat throttles the account for asking too often, so it is hard to tell which of the two hit you.

## Keeping the feed alive

1. Look up each account's original ID (gh_…) once with [Official Account search](/apis/wechat_mp/accounts/search/).
2. Twice a day, call article history for each ID and keep links you haven't seen.
3. Post the new ones to your chat, RSS file or database.

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
WEBHOOK = os.environ["CHAT_WEBHOOK_URL"]  # your Feishu / Slack / WeCom bot

def new_articles(gh, seen):
    body = requests.get(API + "/v1/wechat_mp/list/account_articles",
                        headers=H, params={"id": gh, "fields": "title,url,published_at"},
                        timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{gh}: {body['code']} {body['message']}")
    return [a for a in body["data"]["items"] if a["url"] not in seen]

seen = set()  # load this from disk in a real job
for a in new_articles("gh_363b924965e9", seen):
    requests.post(WEBHOOK, json={"text": f"{a['title']}\n{a['url']}"}, timeout=30)
```

## Cost

| Accounts | Checks a day | Calls a month | Cost a month |
|---|---|---|---|
| 15 | 2 | 900 | $25.20 |
| 15 | 6 | 2,700 | $75.60 |
| 50 | 1 | 1,500 | $42.00 |

Most accounts publish once a day at most, so checking more often than twice rarely finds anything new, and a check that comes back empty or fails at the platform is charged like any other.

## Limits

- You get what the account has published publicly: title, link, summary and publish time. Reads and likes are usually not included in the list (null, listed in `meta.unavailable`); [article stats](/apis/wechat_mp/articles/metrics/) returns them per article for $0.045.
- Full text is a separate call to [article detail](/apis/wechat_mp/articles/get/) at $0.022 per article.
- If an account moves to a new account through WeChat's account migration, search for it again: the new account has a new original ID.

## When to keep the scan-based setup

we-mp-rss is free, and for a handful of feeds you read yourself, a rescan every few days is a fair price. Set up its expiry notification so you hear about it the same day. If the account you care about is your own, WeChat's official API lists your published articles without any third party. For a team feed that has to arrive every day, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I find WeChat Official Accounts in a niche to advertise with?](https://okdata.online/answers/find-wechat-official-accounts-by-topic/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/rachelos/we-mp-rss/issues/417
- https://github.com/rachelos/we-mp-rss/issues/413
- https://github.com/rachelos/we-mp-rss/issues/418

Updated 2026-11-12
