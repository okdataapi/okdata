Canonical page: https://okdata.online/answers/wechat-official-account-rss-feed/

# How do I subscribe to a WeChat Official Account via RSS?

> WeChat has no RSS. Generate a real RSS feed for any WeChat Official Account from its article list, host it anywhere, read it in any reader. Cost and code.

**Short answer: **WeChat doesn't offer RSS, so you build the feed: call okdata's Official Account article history for the account ($0.028 per call, 10 newest articles) and write the items into an RSS file your reader polls. One account refreshed twice a day costs $1.68 a month; twenty accounts cost $33.60.

You read everything else in Reeder, Inoreader or Folo, and the Official Accounts you care about are the one thing stuck inside the WeChat app. WeChat has never offered RSS, so the feed has to be generated. The part that needs data is small: [Official Account article history](/apis/wechat_mp/accounts/articles/list/) returns an account's 10 newest articles with title, link, summary and publish time, which maps one to one onto RSS items. A script writes that into `feed.xml`, and your reader polls the file like any other feed.

## Steps

1. Find the account's original ID (gh_…) once with [Official Account search](/apis/wechat_mp/accounts/search/), $0.064 per account returned.
2. Run the script below on a schedule (cron, a GitHub Action, a small server).
3. Put `feed.xml` somewhere your reader can reach: a static host, an object storage bucket, or a local folder if your reader runs on the same machine.

```python
import os, requests
from email.utils import format_datetime
from datetime import datetime
from xml.sax.saxutils import escape

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
GH = "gh_363b924965e9"

body = requests.get(API + "/v1/wechat_mp/list/account_articles", headers=H,
                    params={"id": GH}, timeout=60).json()
if body["code"] != "ok":
    raise SystemExit(f"{body['code']}: {body['message']}")

items, name = [], GH
for a in body["data"]["items"]:
    name = a["author"]["name"] or name
    date = format_datetime(datetime.fromisoformat(a["published_at"].replace("Z", "+00:00")))
    items.append(f"<item><title>{escape(a['title'] or '')}</title><link>{escape(a['url'])}</link>"
                 f"<guid>{escape(a['url'])}</guid><pubDate>{date}</pubDate>"
                 f"<description>{escape(a['text'])}</description></item>")

rss = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
       f"<title>{escape(name)}</title><link>https://mp.weixin.qq.com/</link>"
       f"<description>{escape(name)} via okdata</description>{''.join(items)}</channel></rss>")
open("feed.xml", "w", encoding="utf-8").write(rss)
```

## How often to refresh, and what it costs

Each refresh is one call per account, whether or not anything new was published.

| Feeds | Refreshes a day | Calls a month | Cost a month |
|---|---|---|---|
| 1 | 2 | 60 | $1.68 |
| 20 | 2 | 1,200 | $33.60 |
| 20 | 6 | 3,600 | $100.80 |

Search with `view=full` tells you `ext.articles_per_week` for each account. An account that posts twice a week doesn't need six refreshes a day; once is plenty.

## Limits

- The item description is the article's summary, not the full text. For full text in the feed, add one [article detail](/apis/wechat_mp/articles/get/) call per new article at $0.022, and cache it so you never fetch the same article twice.
- Only published, public articles appear. A deleted article disappears from the next refresh, but readers keep what they already fetched.
- A refresh that fails at the platform is charged like any call. If a refresh fails, keep the old `feed.xml` instead of overwriting it with an empty one.

## Free alternatives

Self-hosted projects such as wewe-rss and we-mp-rss produce WeChat RSS feeds at no cost; they rely on a WeChat Reading account or an Official Account backend login that you keep signed in. RSSHub has had WeChat-related routes too; check which still work for your accounts. They are a good fit for a few personal feeds. The API route suits feeds that other people or other systems depend on. Prices for every endpoint are on the [pricing page](/pricing/).

## Use the open-source repo

Fork our open-source [wechat-rss](https://github.com/okdataapi/wechat-rss), list the accounts, and GitHub Actions refreshes RSS and Atom feeds on a schedule, published with GitHub Pages. No QR login and no server.

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [Why can't ChatGPT or Claude read a WeChat article link, and how do I fix it?](https://okdata.online/answers/ai-read-wechat-article-link/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I find a WeChat Official Account's biz or original ID (gh_)?](https://okdata.online/answers/find-wechat-official-account-id/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/DIYgod/RSSHub/issues/64
- https://github.com/cooderl/wewe-rss/issues/252

Updated 2026-11-29
