Canonical page: https://okdata.online/compare/chinese-social-media-data-apis/

# Chinese social media data APIs: how to choose the best one (2026)

> Douyin, Xiaohongshu, WeChat, Weibo, Bilibili, Kuaishou, Zhihu: five checks before you pick a Chinese social media data API, and one keyword searched on nine platforms.

No official API covers Chinese social media. Each platform's open platform serves its own merchants, its advertisers or the users who sign in to your app, so other accounts' public posts, comments and creators come either from crawlers you run or from a third-party data API. Choose the API that goes deep enough on your platforms, returns engagement numbers, can sort by newest and needs no platform login. okdata reads 49 Chinese platforms with one API key and no platform account, from $0.00033 a call. On 25 December 2026 a search for 咖啡 (coffee) on nine of them, with two reruns and one article's read count, came to $0.3115 at the listed prices.

Updated 2026-12-25 · Other options checked on 2026-11-12

Brands checking how they come across in China, agencies, researchers and people building AI agents end up asking the same thing: which API gets me Douyin, Xiaohongshu, WeChat and Weibo data, preferably without a Chinese account? This page sorts the options by kind instead of naming products. It covers what each platform's own API reads, five things to check in any third-party API, and what one keyword returned on nine platforms through okdata on 25 December 2026.

## What the official APIs cover

Every large Chinese platform runs an open platform, and each one is built for the platform's own partners. The table sums up their own pages, read on 2026-11-12 and listed under Sources.

| Platform | What the official API reads | Other accounts' public posts |
|---|---|---|
| Douyin | Profiles, uploads and follower data of the users who authorise your app; with the "Douyin video search" capability, a keyword search that returns title, cover, author and likes | Search with those four fields; the OpenAPI list no longer has video-list or comment-list endpoints |
| Xiaohongshu | A shop's products, orders, after-sales, inventory, logistics and finance; an advertiser's own ad reports and sponsored notes, where Pugongying apps need CNY 5 million of spend in the past year | No note search and no comments |
| WeChat Official Accounts | The calling account's own published articles, with its AppID and AppSecret, from a whitelisted server IP | None |
| WeChat Channels | The Channels shop, local-services deals and the 视频号助手 API, which reads your own account | None |
| Weibo | Through OAuth, the authorising user's profile, posts and home timeline, the comments on a post and a few write calls | Keyword search is not in the standard list; the advanced `search/topics` only searches inside a #topic# and returns the newest 200 |

If the data is about your own accounts, shop or ads, start with these. For everyone else's public content, the choice is between crawlers you run and a third-party data API.

## Five things to check

**Depth on the platforms you need.** "Supports Xiaohongshu" can mean note search alone, or search plus comments and replies, a creator's full list of notes and the creator listings on Pugongying. Write down the calls your job needs (for brand monitoring that is usually search, comments and a creator's posts) and check each one on each platform.

**Whether the results carry the numbers.** In the run below, WeChat article search and WeChat Channels search came back with no engagement counts at all, and Toutiao search with comment counts only. On WeChat the read count is a second call per article: [article metrics](https://okdata.online/apis/wechat_mp/articles/metrics/) returned 61 reads and 2 shares for one of the results, at $0.045 a call. Budget for those second calls.

**Freshness and order.** The default search order is rarely newest first. Douyin's default answer held seven videos, the newest from 18 August 2026; with `sort=latest` all seven were from the day before. Kuaishou's default gave eight videos from April 2025 to August 2026, and `sort=latest` gave ten, the newest about two hours old. Weibo's default answer already started with a post from two seconds before the call. For monitoring, check that an API passes through the platform's own sort and time filters.

**Logins and account risk.** Crawlers you run usually need your own platform account, signed in by QR code or cookie. Xiaohongshu answers heavy reading with risk-control errors such as [status 461](https://okdata.online/answers/xiaohongshu-461-status-code/) and can restrict the account doing it ([the ban risk](https://okdata.online/answers/xiaohongshu-scraping-account-ban-risk/)). Ask whether a third-party API wants a cookie of yours for any endpoint.

**Language, payment and AI access.** Teams outside China need English docs and a way to pay without a Chinese bank account; teams inside China want Alipay or WeChat Pay. If an AI agent will make the calls, look for an MCP server and check that the agent can read a price before it spends anything.

## One keyword on nine platforms

On 25 December 2026, between 08:38 and 08:44 UTC, we searched 咖啡 (coffee) once on each platform with the default settings, then searched Douyin and Kuaishou again with `sort=latest`. Dates are in UTC.

| Platform | Endpoint | Results on page one | Counts in the results | Newest result | Price of the page |
|---|---|---|---|---|---|
| Douyin | [video search](https://okdata.online/apis/douyin/videos/search/) | 7 | likes, comments, shares, favorites | 18 Aug 2026; 24 Dec with `sort=latest` | $0.022 |
| Xiaohongshu | [note search](https://okdata.online/apis/xiaohongshu/notes/search/) | 20 | likes, comments, shares, favorites | 22 Dec 2026 | $0.045 |
| WeChat Official Accounts | [article search](https://okdata.online/apis/wechat_mp/articles/search/) | 20 | none | 3 May 2026 | $0.009 |
| WeChat Channels | [video search](https://okdata.online/apis/wechat_channels/videos/search/) | 10 | none | 24 Dec 2026 | $0.095 |
| Bilibili | [video search](https://okdata.online/apis/bilibili/videos/search/) | 20 | views, likes, comments, favorites | 25 Dec 2026 | $0.0025 |
| Weibo | [post search](https://okdata.online/apis/weibo/posts/search/) | 8 | likes, comments, reposts | 25 Dec 2026, two seconds before the call | $0.0025 |
| Kuaishou | [video search](https://okdata.online/apis/kuaishou/videos/search/) | 8; 10 with `sort=latest` | views, likes, comments, shares, favorites, reposts | 17 Aug 2026; 25 Dec with `sort=latest` | $0.022 |
| Zhihu | [post search](https://okdata.online/apis/zhihu/posts/search/) | 15, 12 of them dated | likes, comments, favorites | 25 Dec 2026, eleven minutes before the call | $0.0025 |
| Toutiao | [post search](https://okdata.online/apis/toutiao/posts/search/) | 9 | comments | 25 Dec 2026 | $0.022 |

The nine default searches cost $0.2225 at the listed prices, and all twelve calls $0.3115. Three of the differences matter when you pick an API:

- Page sizes differ, so compare the price per result rather than per call. A page of Douyin search held 7 results; a page of Bilibili search held 20.
- The counts differ too. Plan a second call for WeChat reads, and expect only comment counts from Toutiao search.
- The default order hides fresh posts on Douyin and Kuaishou. Ask for `sort=latest` when you follow a topic day by day.

All nine answers had the same shape, a list of posts with `text`, `author`, `published_at` and `metrics`, so one loop read them all. It is under How to try it.

## Side by side

| Option | Other accounts' public data | Platform login | AI and MCP | How you pay |
|---|---|---|---|---|
| The platforms' own open platforms | Little, as in the first table | App review, company credentials or each user's OAuth | Not stated on the pages read | Varies; access usually starts with an application |
| Open-source crawlers you run | Whatever the project supports, until the platform changes | Usually your own account, by QR code or cookie | Depends on the project | Free code; you pay for servers, proxies and accounts |
| General-purpose scraping marketplaces | Depends on each scraper | Check whether a scraper asks for your cookies | Check the provider's docs | Per result or per run; check the pricing page |
| Other per-call Chinese data APIs | Compare the endpoint lists; depth varies most on WeChat and on creator data | Usually an API key | Check the provider's docs | Often a CNY balance; check the smallest top-up and the currency |
| okdata | 1408 endpoints on 146 platforms, 49 of them Chinese: search, comments, profiles, a creator's posts, Xingtu and Pugongying creator listings | None: one API key | Hosted MCP server at `https://api.okdata.online/mcp`; `find` and `describe` are free | A US-dollar balance, $0.20 trial credit, top-ups from $15 by card, Alipay or WeChat Pay |

## Where okdata differs

- **One shape for every platform.** A Douyin video, a Xiaohongshu note and a Weibo post all come back as a post with `text`, `author`, `published_at` and `metrics`. The run above used one loop and one parser.
- **The platforms' own filters.** Sort and time filters are passed through where the platform has them: `sort=latest` on [Douyin video search](https://okdata.online/apis/douyin/videos/search/), a day, week or half-year window on [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/), start and end dates on [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/).
- **Creators as well as posts.** [Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) and [Pugongying creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) return the marketplace listings brands use to compare creators and their rates.
- **No account of yours.** No QR code, no cookie and no Chinese phone number.
- **Prices before the call.** Every endpoint page lists its price, and the free MCP `describe` tool tells an agent what a call costs before it makes it.

## When okdata is the wrong choice

- **You need to publish, reply or send messages.** okdata only reads public data. Use the platform's own tools.
- **You need private numbers about your own accounts**, such as an Official Account's daily follower changes or the audience data of your own Douyin videos. The official APIs give you those under your own credentials.
- **You run a shop.** Orders, stock and after-sales are in the platforms' e-commerce open platforms.
- **You want private spaces.** Chats, groups, WeChat Moments and follower lists are not public, and no API should be reading them.
- **You crawl at very high volume and have engineers for the upkeep.** [Self-hosted scraper vs API cost](https://okdata.online/answers/self-hosted-scraper-vs-api-cost/) and [scraping it yourself vs a per-call API](https://okdata.online/compare/scraping-vs-data-api/) work through when that pays off.

For one platform at a time, see the comparisons for [Douyin](https://okdata.online/compare/douyin-data-apis/), [Xiaohongshu](https://okdata.online/compare/xiaohongshu-data-apis/) and [WeChat Official Accounts](https://okdata.online/compare/wechat-official-account-data-apis/), and [MCP servers for Xiaohongshu, Douyin and WeChat](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/) for agents.

## How to try it

New okdata accounts usually get $0.20 of trial credit, and the [quickstart](https://okdata.online/docs/quickstart/) walks through the first request. This is the loop from the run, with the paths the API uses:

```python
import os

import requests

KEY = os.environ["OKDATA_API_KEY"]
SEARCHES = {
    "Douyin": "/v1/douyin/search/videos",
    "Xiaohongshu": "/v1/xiaohongshu/search/notes",
    "WeChat Official Accounts": "/v1/wechat_mp/search/articles",
    "WeChat Channels": "/v1/wechat_channels/search/videos",
    "Bilibili": "/v1/bilibili/search/videos",
    "Weibo": "/v1/weibo/search/posts",
    "Kuaishou": "/v1/kuaishou/search/videos",
    "Zhihu": "/v1/zhihu/search/posts",
    "Toutiao": "/v1/toutiao/search/posts",
}

for platform, path in SEARCHES.items():
    r = requests.get("https://api.okdata.online" + path, params={"query": "咖啡"},
                     headers={"Authorization": f"Bearer {KEY}"}, timeout=60)
    r.raise_for_status()
    items = r.json()["data"]["items"]
    dates = [i["published_at"] for i in items if i.get("published_at")]
    counts = sorted({k for i in items
                     for k, v in (i.get("metrics") or {}).items() if v is not None})
    newest = max(dates, default="-")[:10]
    shown = ", ".join(counts) or "none"
    print(f"{platform}: {len(items)} results, newest {newest}, counts: {shown}")
```

What it printed on 25 December 2026:

```text
Douyin: 7 results, newest 2026-08-18, counts: comments, favorites, likes, shares
Xiaohongshu: 20 results, newest 2026-12-22, counts: comments, favorites, likes, shares
WeChat Official Accounts: 20 results, newest 2026-05-03, counts: none
WeChat Channels: 10 results, newest 2026-12-24, counts: none
Bilibili: 20 results, newest 2026-12-25, counts: comments, favorites, likes, views
Weibo: 8 results, newest 2026-12-25, counts: comments, likes, reposts
Kuaishou: 8 results, newest 2026-08-17, counts: comments, favorites, likes, reposts, shares, views
Zhihu: 15 results, newest 2026-12-25, counts: comments, favorites, likes
Toutiao: 9 results, newest 2026-12-25, counts: comments
```

To let an agent do the same, add the [MCP server](https://okdata.online/mcp/) to Claude, Cursor or ChatGPT and ask it to state the cost before it starts.

## Questions

### Is there one official API for all Chinese social media?

No. Douyin, Xiaohongshu, WeChat, Weibo and the others each run their own open platform for their merchants, advertisers and the users who authorise an app. None of the pages read for this comparison offers other accounts' posts and comments in general.

### Can I get the data in English from outside China?

Yes. Field names, docs and error messages are in English, the posts themselves stay in Chinese, and you can pay by card in US dollars. [Chinese social media data in English](https://okdata.online/answers/chinese-social-media-api-english/) goes into more detail.

### Do I need a Chinese phone number or a platform account?

No. Every call is an HTTPS request with your okdata key.

### How fresh is a search?

Every answer carries `meta.fetched_at`, the time it was read. In the run above the newest Weibo post was two seconds older than the answer and the newest Zhihu post eleven minutes older. Where the platform has a newest-first order, pass `sort=latest`.

### Can I use it from Coze, Dify, Claude or Cursor?

Yes. Claude and Cursor connect to the MCP server at `https://api.okdata.online/mcp` with your key in the `Authorization` header. Dify has a okdata plugin in its Marketplace, and Coze can build a plugin from the same HTTP endpoints; [Douyin and Xiaohongshu data in Coze or Dify](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/) walks through both.

## Endpoints mentioned

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.search.videos`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`: $0.045 per call · about 20 notes per page
- [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/) `wechat_mp.search.articles`: $0.009 per call · about 20 articles per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.metrics.article`: $0.045 per call
- [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) `wechat_channels.search.videos`: $0.095 per call · about 10 videos per page
- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.search.videos`: $0.0025 per call · about 20 videos per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.search.posts`: $0.0025 per call · about 10 posts per page
- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) `kuaishou.search.videos`: $0.022 per call · about 10 videos per page
- [Zhihu search](https://okdata.online/apis/zhihu/posts/search/) `zhihu.search.posts`: $0.0025 per call · about 20 posts per page
- [Toutiao search](https://okdata.online/apis/toutiao/posts/search/) `toutiao.search.posts`: $0.022 per call · about 10 posts per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [How to export WeChat Channels video comments and replies](https://okdata.online/guides/wechat-channels-video-comments/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Channels API in Python: videos and comments (2026)](https://okdata.online/guides/wechat-channels-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)

## Sources

- [Douyin Open Platform: OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (read 2026-11-12)
- [Douyin Open Platform OpenAPI: Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (read 2026-11-12)
- [Xiaohongshu e-commerce open platform: API docs](https://open.xiaohongshu.com/document/api) (read 2026-11-12)
- [Xiaohongshu marketing open platform: access (Juguang, Pugongying)](https://ad-market.xiaohongshu.com/docs-center?bizType=943&articleId=4437) (read 2026-11-12)
- [WeChat Official Account API: list published articles (获取已发布的消息列表)](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (read 2026-11-12)
- [WeChat Open Docs: Channels (视频号) introduction and API index](https://developers.weixin.qq.com/doc/channels/) (read 2026-11-12)
- [Weibo Open Platform: 微博API (interface list)](https://open.weibo.com/wiki/%E5%BE%AE%E5%8D%9AAPI) (read 2026-11-12)
- [Weibo Open Platform: 2/search/topics](https://open.weibo.com/wiki/2/search/topics) (read 2026-11-12)

## Other comparisons

- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [How to collect Douyin comments: API, crawler or no-code (2026)](https://okdata.online/compare/douyin-comment-scraping/)
- [Douyin data APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/douyin-data-apis/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)
- [Xiaohongshu data APIs: official, third-party or open-source (2026)](https://okdata.online/compare/xiaohongshu-data-apis/)
