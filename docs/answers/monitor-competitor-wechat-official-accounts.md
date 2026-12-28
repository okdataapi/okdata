Canonical page: https://okdata.online/answers/monitor-competitor-wechat-official-accounts/

# How do I monitor competitors' WeChat Official Accounts for new articles?

> A daily digest of what competitors published on WeChat: new articles and the headline slot, with reads, likes and full text for each headline. Endpoints, cost and code.

**Short answer: **Check each competitor's Official Account once a day with okdata's Official Account article history ($0.028 per call, the 10 newest articles with titles, links and headline slot; reads and likes are usually not included). For the headline, get its reads and likes from article stats ($0.045 per article) and its full text from article detail ($0.022). Eight competitors cost $22.80 a month for all three.

A skincare brand watches eight competitors on WeChat. Every morning the team wants one message: who published yesterday, what went in the headline slot, and how many reads the headline had so far. That digest takes one call per competitor to [Official Account article history](/apis/wechat_mp/accounts/articles/list/), one [article stats](/apis/wechat_mp/articles/metrics/) call for each headline whose numbers you want, and one [article detail](/apis/wechat_mp/articles/get/) call for each headline you want to read in full.

## What each call gives you

- **The list**: title, link, summary, cover and publish time of each article. With `view=full`, `ext.position` says where it sat in the push: 1 is the headline slot, 2 and up are the secondary pieces. Reads and likes are usually not included in the list; they come back null.
- **Article stats**, by the article's link: reads, likes, recommends (在看, `ext.recommends` with `view=full`), shares, saves and comments at the moment you ask.
- **Article detail**, by the same link: the full text.

The headline slot tells you what the competitor bets on that day, and it is also where most of the reads go, so it is the one worth paying a stats call for. Secondary pieces get a fraction of the reads by design.

## Cost

| Setup | Calls a month | Cost a month |
|---|---|---|
| 8 competitors, list once a day | 240 | $6.72 |
| Plus reads and likes of each day's headline | +240 | $17.52 |
| Plus full text of each day's headline | +240 | $22.80 |
| 25 competitors, list only | 750 | $21.00 |

Stats are one call per article, so they scale with what the competitors publish, not with how many you follow. If a competitor pushes four articles a day and you want numbers for all of them, that is 120 stats calls a month for that account alone, $5.40. Headlines only keeps it to one a day.

You need each competitor's original ID (gh_…) once; [Official Account search](/apis/wechat_mp/accounts/search/) finds it by name for $0.064 per account returned.

## The morning digest

```python
import os, datetime, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
RIVALS = {"Brand A": "gh_aaaaaaaaaaaa", "Brand B": "gh_bbbbbbbbbbbb"}
since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)).isoformat()

lines = []
for name, gh in RIVALS.items():
    body = requests.get(API + "/v1/wechat_mp/list/account_articles", headers=H, timeout=60,
                        params={"id": gh, "view": "full"}).json()
    if body["code"] != "ok":
        lines.append(f"{name}: could not check ({body['code']})")
        continue
    for a in body["data"]["items"]:
        if a["published_at"] < since:
            continue
        if a.get("ext", {}).get("position") != 1:
            lines.append(f"{name} [secondary] {a['title']}\n{a['url']}")
            continue
        stats = requests.get(API + "/v1/wechat_mp/metrics/article", headers=H, timeout=60,
                             params={"url": a["url"]}).json()
        reads = stats["data"]["item"]["metrics"]["views"] if stats["code"] == "ok" else None
        lines.append(f"{name} [HEADLINE] {a['title']} — reads {reads if reads is not None else 'n/a'}\n{a['url']}")

print("\n".join(lines) or "No new articles yesterday.")
```

## Reading the numbers fairly

- Reads keep climbing for days. A headline checked the morning after will look weaker than last week's headline checked after seven days. For comparisons, call article stats again a week later and compare like with like.
- In the list, `metrics.views` and `metrics.likes` are usually null and `meta.unavailable` names them. Treat that as unknown, not zero, and take the numbers from article stats.
- WeChat shows reads past 100,000 as 10万+, so a very big headline comes back as 100001; with `view=full`, `ext.reads_capped` says so.
- The accounts are public, but the articles belong to their authors: summarise and link rather than republish.

## Other ways to do it

Following the accounts in WeChat yourself is free and works for three or four competitors if someone reads them daily. Subscription dashboards for Official Accounts are better when you want industry leaderboards and long historical read curves rather than your own list. If you also want a competitor's Douyin, Xiaohongshu or Weibo activity in the same digest, the [competitor monitoring guide](/solutions/competitor-monitoring/) shows the other platforms.

## Endpoints used

- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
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

- https://github.com/rachelos/we-mp-rss/issues/398
- https://github.com/rachelos/we-mp-rss/issues/393

Updated 2026-11-12
