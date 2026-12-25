Canonical page: https://okdata.online/answers/douyin-open-platform-api-access/

# How do you get Douyin Open Platform API access, what are the quotas, and is it free?

> What Douyin's official Open Platform asks before you can call it: a test app capped at 100 calls a day per scope, an ICP-filed website to go live, and rules against data services.

**Short answer: **Douyin's Open Platform lists no per-call price, but access is gated: a new app is a test app capped at 100 calls a day per permission scope, going live needs a website with a Chinese ICP filing, and keyword video search needs its own approval, while okdata skips that process and charges $0.022 per search page of about 7 videos and $0.0025 per page of comments. The test-app cap falls to zero 120 days after the app is created, and an app that has not gone live by then is banned automatically. Douyin's usage rules also forbid building a data service or running background statistical analysis on what you collect.

A team outside China that sells into the Chinese market usually reaches Douyin's Open Platform with a simple goal: search Douyin for a product category and read what viewers say in the comments. The developer documentation is in Chinese, and the first app you create turns out to be a test app with a small daily allowance. To lift it you must take the app live, which needs a website registered in China. Below are the rules on access, quotas and cost as Douyin's own documentation states them, read on 18 December 2026.

## Douyin Open Platform quotas and costs, from the official docs (read 18 Dec 2026)

| Topic | What the documentation says | Source |
|---|---|---|
| App status | A newly created mobile or web app is a test app; it must go live before commercial use | [Taking apps live](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) |
| Test-app quota | A daily cap per permission scope, by app age while not live: 100 calls a day in the first 30 days, 50 from day 30 to 90, 10 from day 90 to 120, 0 after 120 days | [Test apps FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) |
| Banned test apps | A test app that has not gone live within 120 days is banned automatically | [FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq) |
| Going live | Complete the app's basic information and Douyin reviews it within 2 working days; the app's website must have an ICP filing (China's registration for websites, looked up in the MIIT filing system) under the same entity as the developer account, or its parent or branch company | [Taking apps live](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) |
| Applying for a capability | Submit the requested materials; Douyin answers within 5 working days | [Usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) |
| Video search | Scope `aweme.dy.video_search`, which needs the permission "抖音视频垂搜（对外）" (Douyin vertical video search, external); called with a client_token; keyword, count and device_id are required; filters for publish time (any, 1 day, 7 days, half a year) and sort (overall, most liked, newest) | [Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) |
| How quota works | Counted per scope and reset every 24 hours at 8 a.m. Beijing time; the remaining quota shows in the console under app capability management, and you can request more when it runs out; search returns error 28003017 ("quota used up") when it does | [FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq), [Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) |
| Cost | The API documentation lists no per-call price; section 5 of the service agreement says Douyin will collect a deposit depending on the business and may charge technical service fees, with amounts announced separately | [Service agreement](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) |
| What you may do with the data | No publishing platform data without permission; no commercial use of users' personal data, such as building a data-service app, background statistical analysis, or a service that supplies user behaviour data (likes, comments, shares); a capability with no calls for more than 60 days is a breach | [Usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) |

The [OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) itself has profile, relationship and content capabilities, mostly behind user authorization. It has a lookup for a video's basic information, but no endpoint that pages through the comments of any video or the posts of any creator.

## When the official API is enough

- You are building an app for Douyin users: they log in, authorize your app, and you publish for them or show them their own numbers. The platform, its quota and its review are designed around that.
- You need a handful of keyword searches a day, you were granted the vertical search permission, and your use fits the usage rules.
- You have, or can get, a Chinese entity with an ICP-filed website, and you can go live within the 120-day test window.

For competitor research, social listening or data you deliver to clients, it is the wrong tool: there is no endpoint for other people's comments or posts, and the rules forbid data services and background analysis. The page [Can Douyin's official open platform API get other people's videos and comments?](/answers/douyin-open-platform-api/) covers that question in detail.

## What the same jobs cost on okdata

okdata charges per call with an API key: no app, no ICP filing, no review. A new key comes with $0.20 of trial credit.

| Job | Endpoint | Cost |
|---|---|---|
| One page of keyword search | [Douyin video search](/apis/douyin/videos/search/) | $0.022 for about 7 videos |
| 100 search pages, a first-month test app's daily cap | video search ×100 | $2.20 |
| 20 keywords, one page each, daily for 30 days | video search ×600 | $13.20 |
| 1,000 comments on one video | [Douyin video comments](/apis/douyin/videos/comments/list/) ×50 | $0.125 |
| A creator's latest 100 posts | [Douyin account videos](/apis/douyin/users/videos/list/) ×5 | $0.0125 |
| One account's followers and likes | [Douyin account profile](/apis/douyin/users/get/) | $0.0025 |

The per-1,000 numbers, with item counts from a real run on 18 December 2026, are on [How much do 1,000 Douyin videos or comments cost through an API?](/answers/douyin-api-cost-per-1000/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营装备" \
  -d sort=most_liked
```

The query means "camping gear". You get one page of videos with caption, author, publish time and like, comment, share and save counts. Pass a video's id to [Douyin video comments](/apis/douyin/videos/comments/list/) to page through its comments.

## Related

- [Can Douyin's official open platform API get other people's videos and comments?](/answers/douyin-open-platform-api/)
- [How much do 1,000 Douyin videos or comments cost through an API?](/answers/douyin-api-cost-per-1000/)
- [Douyin data APIs compared](/compare/douyin-data-apis/)
- [Official APIs vs data APIs](/compare/official-apis-vs-data-apis/)

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [Douyin Open Platform: OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (read 2026-12-18)
- [Douyin Open Platform: Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (read 2026-12-18)
- [Douyin Open Platform: test apps and permissions FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) (read 2026-12-18)
- [Douyin Open Platform: taking mobile and web apps live](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) (read 2026-12-18)
- [Douyin Open Platform: FAQ (quota, banned test apps)](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq) (read 2026-12-18)
- [Douyin Open Platform: capability application and usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (read 2026-12-18)
- [Douyin Open Platform: mobile and web app service agreement](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list
- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search

Updated 2026-12-18
