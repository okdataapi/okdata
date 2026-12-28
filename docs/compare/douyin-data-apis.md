Canonical page: https://okdata.online/compare/douyin-data-apis/

# Douyin data APIs: official vs third-party vs open-source (2026)

> Choosing a Douyin video, comment and user data API: the Douyin Open Platform, third-party data services, open-source crawlers and subscription dashboards compared on data, cost, login and risk.

okdata reads public Douyin data with one API key and no Douyin account: video search costs $0.022 a page and video comments $0.0025 a page of about 20, with video detail, play counts, replies, profiles and user posts alongside, and a call that reaches the platform is charged even when it comes back empty or failed. The other routes fall into four kinds: the Douyin Open Platform, which reads only accounts that authorised your app (its keyword video search must be enabled separately and returns no comments); third-party data services, billed per call, whose coverage, unit prices and billing rules differ; open-source crawlers, free but you maintain the logins, signatures and proxies; and subscription dashboards, sold monthly or yearly for marketers who do not code.

Updated 2026-11-12 · Other options checked on 2026-11-12

The first question about Douyin data is usually whether there is an official API. There is, but it serves accounts that authorise your app. To read competitors, creators and keyword results, most teams end up with a third-party data service, an open-source crawler or a subscription dashboard. First what okdata returns and what it costs, then the four kinds of option side by side.

## What okdata returns and what it costs

okdata is a per-call data API: 143 platforms and 1395 endpoints behind one key, with no Douyin account needed. For Douyin:

- [Video search](https://okdata.online/apis/douyin/videos/search/): public videos by keyword, $0.022 a page.
- [Video comments](https://okdata.online/apis/douyin/videos/comments/list/): about 20 comments a page for $0.0025, each with likes, reply count, time and IP location; about $0.125 per 1,000.
- [Comment replies](https://okdata.online/apis/douyin/comments/replies/list/): the replies under a top-level comment, $0.0025 a page.
- [User posts](https://okdata.online/apis/douyin/users/videos/list/) at $0.0025 a page and [profiles](https://okdata.online/apis/douyin/users/get/) at $0.0025 a call.
- [Video detail](https://okdata.online/apis/douyin/videos/get/) at $0.0025 and [play counts](https://okdata.online/apis/douyin/videos/metrics/) at $0.0025 a call.

There are also account search, hot search, hashtag videos, Ocean Engine index and Xingtu creator endpoints, each priced on its page. A call that reaches the platform takes its listed price, even when the answer is empty, not found or failed; calls stopped before that, such as bad parameters, cost nothing. Details are in [billing](https://okdata.online/docs/billing/). New accounts get $0.20 of trial credit, and top-ups start at USD 15 by card, Alipay or WeChat Pay. Every platform answers in the same shape, and the same key works for AI agents through the [MCP server](https://okdata.online/mcp/).

## The comparison

The Douyin Open Platform row comes from its own documentation, read on 2026-11-12. The other rows describe what each kind of option has in common; for any one service, its own docs and pricing page are what count.

| Option | Data | Cost | Login or cookie | Risk and upkeep | Suits |
|---|---|---|---|---|---|
| Douyin Open Platform (official) | Authorised users' profiles, basic data on their own uploads, follower data; with the "Douyin video search" capability, keyword search of public videos returning only title, cover, author and likes | Per-endpoint prices not stated | App review; most endpoints need user OAuth, search uses the app token | Most compliant; the OpenAPI list no longer has video-list or comment-list endpoints; the rules forbid building data services on user data | Tools for your own or clients' accounts |
| Third-party data services | Public videos, comments and replies, profiles and posts, search results; coverage varies | Per call or per item; unit prices, minimum top-ups and whether failed or empty calls are charged differ, and some prices appear only after sign-up | An API key; a few creator endpoints may need your own cookie | No crawler to maintain; depends on the service's reliability and billing rules | Other people's public data in code or an AI agent |
| okdata | Video search and detail, play counts, comments and replies with IP location, profiles and posts, account search, hot search, hashtag videos, Ocean Engine index and Xingtu creator data | Comments $0.0025 a page, search $0.022 a page; $0.20 trial, top-ups from USD 15 by card, Alipay or WeChat Pay | A key, no Douyin account | Empty and failed answers from the platform are charged; read-only | Public data in code or an AI agent |
| Open-source crawlers | Keyword search, given videos, comments and replies, creator pages; most cover other platforms too | Free; your machine and proxies | Most log in by QR code, phone or cookie; some use guest identities but then get no search results | You fix broken logins and signatures; some licences forbid commercial use; logged-in accounts can be restricted | Learning, research, small one-off jobs |
| Subscription dashboards | Rankings, creators, live commerce and video data in a web dashboard with exports | Monthly or yearly membership; higher plans show more | A dashboard account | Data mostly stays in the dashboard; an API, where offered, is arranged separately | Marketers who do not code |

## The official platform

Most Douyin Open Platform endpoints act for a user who has logged in and authorised your app, and read that user's own things: profile, uploaded videos, follower data. "Query video basic info" can only look up videos uploaded by the access token's user; "fans' hot comments" returns data only for accounts above 3,000 followers.

Of the endpoints we found, the one that reads unauthorised public content is [video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search): it uses the app's client token, needs the "Douyin video vertical search" capability and a quota, and returns video ID, title, cover, nickname, avatar, like count and link, with no comments.

Two things to know first:

- The OpenAPI list we read on 2026-11-12 no longer includes video-list or comment-list endpoints, and the old comment-management pages show "page not found".
- The usage rules forbid using personal data to build "data-service apps", for back-office statistical analysis, or to provide services that obtain user behaviour data such as likes, comments and shares.

The official route suits publishing, management and reporting for accounts you manage, not competitor or keyword research. More in [can the Douyin Open Platform read other people's videos and comments](https://okdata.online/answers/douyin-open-platform-api/).

## Third-party data services

These turn public Douyin data into HTTP endpoints behind one key: no Douyin account and no crawler to maintain. They differ on a handful of points worth checking one by one:

- **Coverage**: whether the endpoints you need exist, such as comment replies, play counts, account search or hashtag videos. "Supports Douyin" is not enough; read the endpoint list.
- **Billing unit**: per call, per page or per item, and how many items a page holds. With per-page billing, the page size sets what 1,000 comments cost.
- **Failures and empty results**: whether timeouts, platform errors and bad parameters are charged, and whether a successful but empty answer is.
- **Public prices**: some pricing pages list every endpoint; others show prices only after sign-up or through sales.
- **Login**: most endpoints need only the key; a few creator back-office endpoints may ask for your own cookie, which puts the account risk back on you.
- **Top-ups and payment**: the minimum top-up, whether Alipay or WeChat Pay work, and whether the balance expires.

okdata's answers are in the section above and in [billing](https://okdata.online/docs/billing/): per page or per call, every price public on its endpoint page, empty and failed answers from the platform charged like any call, and no cookie of yours needed.

## Open-source crawlers

Open-source crawlers usually keep a logged-in session with browser automation such as Playwright. For Douyin they typically offer keyword search, given videos, comments and second-level replies and creator pages, and many cover Xiaohongshu, Kuaishou and other platforms too. Some projects do not use your cookie and mint guest identities instead; the catch is that Douyin gives guests no search results or hashtag posts, so these read only by video link or account.

They are free, but you supply the servers and proxies, and someone has to fix them whenever signatures or pages change. Running them on a logged-in account risks that account being restricted. Read the licence too: some projects allow only non-commercial learning and research and forbid large-scale crawling, and some repositories have no licence file at all. The Douyin Open Platform's developer agreement also calls reading platform data with spiders or bots "illegal acquisition", which matters for commercial projects; see [scraping vs a data API](https://okdata.online/compare/scraping-vs-data-api/).

## Subscription dashboards

Dashboards sell memberships: rankings, creators, live commerce and video data in a web interface, with exports to Excel by plan. They are priced monthly or yearly, and higher plans show more data and allow more exports. Their strength is ready-made analysis and rankings, which suits marketers who do not code. Their limit is that the data mostly stays in the dashboard: getting it into your own system or an AI agent usually means asking about an API separately, if one is offered at all.

## How to choose

- **Tools for your own or clients' accounts** (publishing, replying to your own comments, your own stats): the Douyin Open Platform.
- **Public videos and comments of others, in code or an agent**: a third-party data service. Compare three things first: unit price and page size, whether failed and empty calls are charged, and whether prices are public.
- **Learning or one-off research, accepting account risk**: an open-source crawler, after checking that its licence allows your use.
- **Marketers browsing rankings and creators without code**: a subscription dashboard.

## What okdata does not do

- It cannot post videos, comment, like or send messages; it reads public data only.
- It has no back-office data such as completion rate, revenue or your own videos' traffic sources.
- Comments come in the platform's hottest-first order only, not by time; deleted and folded comments are missing.
- It has no real-time live-room data.

## Try it

Sign up for $0.20 of trial credit, no card needed. Search videos, then fetch comments:

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=camping gear'

curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7301234567890123456'
```

The full workflow with Python is in [export Douyin video comments](https://okdata.online/guides/douyin-video-comments/), and comment collection is compared on its own in [how to collect Douyin comments](https://okdata.online/compare/douyin-comment-scraping/).

## Questions

### Does Douyin have an official API for other people's comments?

No. The official platform is built on user authorisation and reads the authorising account's own data. The OpenAPI list we read on 2026-11-12 has no comment-list endpoint, and video search, the one endpoint that reads unauthorised content, returns no comments. Comments on other people's videos come from third-party data services or crawlers.

### What does a Douyin data API cost?

On okdata, comments cost $0.0025 a page (about $0.125 per 1,000), video search $0.022 a page and profiles $0.0025 a call. Prices across third-party data services vary widely, and some are shown only after sign-up; compare the total for one job, such as 10,000 comments, and add the rules for failed and empty calls. The official platform's docs do not state per-endpoint prices, and dashboards charge a membership fee.

### Can I get Douyin data without logging in?

Yes. Third-party data services need only the service's key, and some open-source projects use guest identities, though without search results. Most open-source crawlers log in.

### Can I get a Douyin video's play count?

Most public Douyin responses omit it. okdata's [play count endpoint](https://okdata.online/apis/douyin/videos/metrics/) returns current plays, likes and shares by video ID or link for $0.0025.

### Is using a third-party API compliant?

Public data is still covered by the platform's terms and by the Personal Information Protection Law. Collecting only the fields you need, dropping commenter identities and not reselling raw data lowers the risk considerably. General background is in [is collecting public social data legal](https://okdata.online/answers/is-scraping-public-social-media-data-legal/); for a specific project, ask a lawyer.

## Endpoints mentioned

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.search.videos`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.get.video`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.list.video_comments`: $0.0025 per call · about 20 comments per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.get.user`: $0.0025 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.list.user_videos`: $0.0025 per call · about 20 videos per page
- [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/) `douyin.metrics.video`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [My Douyin scraper stopped working after a signature change. Should I fix it or switch to an API?](https://okdata.online/answers/douyin-scraper-broke-signature/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

- [Douyin Open Platform: OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (read 2026-11-12)
- [Douyin Open Platform OpenAPI: Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (read 2026-11-12)
- [Douyin Open Platform: capability application and usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (read 2026-11-12)
- [Douyin Open Platform: mobile/web app service agreement](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) (read 2026-11-12)
- [Personal Information Protection Law of the PRC](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) (read 2026-11-12)
- [okdata docs: Billing](https://okdata.online/docs/billing/) (read 2026-11-12)

## Other comparisons

- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [How to collect Douyin comments: API, crawler or no-code (2026)](https://okdata.online/compare/douyin-comment-scraping/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)
- [Xiaohongshu data APIs: official, third-party or open-source (2026)](https://okdata.online/compare/xiaohongshu-data-apis/)
