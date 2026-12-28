Canonical page: https://okdata.online/answers/weibo-hot-search-api/

# Is there an API for the Weibo hot search list?

> Get the Weibo hot search list (rank, topic, heat, link) in one HTTP call or MCP tool, with no Weibo login. Price, code, and what the list leaves out.

**Short answer: **Yes. okdata's Weibo hot search (/v1/weibo/list/trends) returns the live board, about 50 rows with rank, topic, heat and a search link, for $0.0025 a call. You need no Weibo account, cookie or app approval, and the promoted rows are already removed.

Weibo does not publish a documented endpoint for its hot search board, so most people either parse the web page or call an internal JSON route that changes without notice. With okdata the board is a single GET request. You get the topics a newsroom editor or a brand's social team is watching right now, in order, with the heat number Weibo prints next to each one.

## The endpoint

[Weibo hot search](/apis/weibo/trends/list/) takes no parameters. Each row has four fields:

| Field | What it holds |
|---|---|
| `rank` | Position on the board; 1 is the top |
| `name` | The topic text, without the # marks |
| `heat` | The heat number Weibo shows, or null when it shows none |
| `url` | A Weibo search link for the topic |

Promoted rows are dropped before the response is built, so the ranks can skip a number where an ad used to sit.

## What it costs

| How often | Calls | Cost |
|---|---|---|
| Once | 1 | $0.0025 |
| Every hour for a day | 24 | $0.06 |
| Every hour for 30 days | 720 | $1.80 |

The board is a single page, so one call always returns the whole list. There is no monthly plan. A call that fails at the platform is charged like any call, so a retry costs one more call.

## Python

```python
import os, requests

r = requests.get(
    "https://api.okdata.online/v1/weibo/list/trends",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=30,
).json()
if r["code"] != "ok":
    raise SystemExit(f"{r['code']}: {r['message']}")

for row in r["data"]["items"][:10]:
    print(row["rank"], row["name"], row["heat"])
```

Add `fields=rank,name,heat` when a model reads the result. The payload gets much shorter.

## What it does not cover

- It is the board as it stands now. There is no date parameter, so yesterday's board exists only if you saved it yesterday.
- The entertainment, local and news sub-boards are not separate endpoints.
- To read what people say under a topic, search the topic with [Weibo post search](/apis/weibo/posts/search/), $0.0025 a page.

## Other ways to get it

- If you look twice a day, the hot search page on weibo.com is free and quicker than any code.
- Open-source projects on GitHub fetch the board on a schedule. They suit you if you are happy to maintain one and fix it when Weibo changes its page.
- Weibo's open platform is the route when you need a formal agreement with Weibo itself. Its APIs need a developer account and approval.

To compare the Weibo board with Douyin, Bilibili and Xiaohongshu, see [trend research](/solutions/trend-research/). Agents such as Claude can call the same endpoint through the [MCP server](/mcp/).

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How can I track Weibo and Bilibili trends in English?](https://okdata.online/answers/track-weibo-bilibili-trends-in-english/)
- [How do I get alerted when my brand or a keyword hits Weibo hot search?](https://okdata.online/answers/weibo-hot-search-brand-alert/)
- [What should a social media monitoring job cost per month?](https://okdata.online/answers/social-listening-monthly-budget/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/DIYgod/RSSHub/issues/954
- https://github.com/imsyy/DailyHotApi/issues/115
- https://www.v2ex.com/t/1018186

Updated 2026-11-12
