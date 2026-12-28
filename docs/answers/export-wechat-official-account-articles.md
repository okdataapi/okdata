Canonical page: https://okdata.online/answers/export-wechat-official-account-articles/

# How do I export all articles of a WeChat Official Account without logging in?

> Export an Official Account's whole article history, with titles, links and full text, with no QR login or WeChat cookies. Three endpoints, the cost, and code.

**Short answer: **Find the account's original ID (gh_…) with okdata's Official Account search, or skip that step if you know its WeChat ID. Page through its history 10 articles per call ($0.028 each), then fetch each article's full text for $0.022. No QR login or cookie is involved. A 500-article account costs $13.04 in full, or $2.04 for titles and links only.

The usual ways to export an Official Account's history need someone to scan a QR code with a WeChat account, and they break when that session expires. With okdata you send an API key and nothing else: no WeChat account, no cookie, no scan.

## The three calls

1. **Find the account.** [Official Account search](/apis/wechat_mp/accounts/search/) takes the account's name and returns matching accounts. The `id` of each is its original ID, for example `gh_363b924965e9`. Search is billed per account returned, up to $0.64 for a full page, so skip it when you already know the account's WeChat ID.
2. **List its articles.** [Official Account article history](/apis/wechat_mp/accounts/articles/list/) takes `id` (the gh_ ID or the WeChat ID) and returns 10 articles per call, newest first, each with title, link and publish time. Pass `page.next_cursor` back as `cursor` until `page.has_more` is false.
3. **Get the full text.** [Official Account article detail](/apis/wechat_mp/articles/get/) takes an article URL and returns the full text as plain text, with the account and the publish time. It carries no reads or likes, and the history list usually does not either.

## What it costs

| Account size | Calls | Cost |
|---|---|---|
| 500 articles, titles and links | 1 + 50 | $2.04 |
| 500 articles, full text | 1 + 50 + 500 | $13.04 |
| Only the 20 newest, full text | 1 + 2 + 20 | $1.136 |

Deleted articles return `not_found` and are charged like any call, as is a call that fails at the platform, so budget for the full count.

Reads and likes are a separate call per article: [Official Account article stats](/apis/wechat_mp/articles/metrics/) takes the link and returns reads, likes, 在看, shares, saves and comments for $0.045. For all 500 articles that adds $22.50. If you only want a sense of what did well, the headlines (`ext.position` 1 with `view=full`) or the last 50 articles, $2.25, are usually enough.

## Code

```python
import json, os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

account = get("wechat_mp/accounts/search", query="36氪")["data"]["items"][0]["id"]

cursor, articles = None, []
while True:
    body = get("wechat_mp/accounts/articles/list", id=account, **({"cursor": cursor} if cursor else {}))
    articles += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

with open("articles.jsonl", "w", encoding="utf-8") as out:
    for a in articles:
        full = get("wechat_mp/articles/get", url=a["url"])["data"]["item"]
        out.write(json.dumps(full, ensure_ascii=False) + "\n")
```

## Good to know

- The exported records have no reads or likes: `metrics.views` and `metrics.likes` are null on article detail and usually on the history list too, and `meta.unavailable` says so. Take them from article stats, and note the date you fetched them: reads keep growing for days.
- A new account's $0.20 trial does not cover a search, which holds up to $0.64 before it runs. Start from a known WeChat ID, or top up first.
- Send an `Idempotency-Key` per article if you run this as a long job, so a retry never pays twice.
- The articles belong to their authors. Export for research, monitoring or archiving your own account, and respect copyright when you republish.

## Endpoints used

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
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

Where people asked this (read 2026-11-12): 

- https://github.com/wechat-article/wechat-article-exporter/issues/127
- https://github.com/wechat-article/wechat-article-exporter/issues/154

Updated 2026-11-12
