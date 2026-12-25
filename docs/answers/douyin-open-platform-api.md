Canonical page: https://okdata.online/answers/douyin-open-platform-api/

# Can Douyin's official open platform API get other people's videos and comments?

> What the Douyin Open Platform covers (accounts that authorize you, a keyword search behind its own permission) and what it does not, plus where to get public data without approval.

**Short answer: **Generally no. The Douyin Open Platform works through user authorization, so an app sees the videos, comments and stats of accounts that log in and grant it access, not arbitrary creators; its keyword video search sits behind a separate permission your app has to be granted. For public videos, comments and profiles of any account, okdata charges per call: $0.022 per search page, $0.0025 per comment page and $0.0025 per profile.

When a Douyin scraper caps out, say it stops at a few hundred comments, the usual advice is to "use the official API instead, it needs an application". Teams apply, wait, and then find the official API answers a different question. It is built for apps that act on behalf of Douyin users who authorize them. So for other people's videos and comments, the answer is generally no.

## What the official platform is for

The Douyin Open Platform (open.douyin.com) lets an approved app, after a user logs in and grants scopes, work with that user's account: their published videos and their statistics, comments on their own videos, follower data, publishing and sharing, mini-programs. Enterprise accounts and ad tools (巨量引擎) add campaign reporting, and Xingtu (巨量星图) is the creator marketplace for advertisers.

Its documentation does list a keyword video search (scope `aweme.dy.video_search`), but as a capability your app must apply for and be granted on its own. What it does not offer, as far as the public documentation shows, is the video list of a creator who has not authorized your app, or comments on someone else's video. That is exactly what most research, monitoring and competitor work needs.

## Public data without authorization

okdata covers that read-only side for any public account:

| Need | Endpoint | Price |
|---|---|---|
| Search all public videos | [video search](/apis/douyin/videos/search/) | $0.022 per page of about 7 |
| Any creator's videos | [account videos](/apis/douyin/users/videos/list/) | $0.0025 per page |
| Comments on any public video | [video comments](/apis/douyin/videos/comments/list/) | $0.0025 per page of about 20 |
| Any account's followers and likes | [account profile](/apis/douyin/users/get/) | $0.0025 |

A competitor review of 10 accounts, 3 pages of videos each, 5 keyword searches and 50 comment pages costs $0.335. No application and no OAuth; top-ups start at $15.

## Example

```bash
curl -G "https://api.okdata.online/v1/douyin/list/user_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=MS4wLjABAAAA...' \
  --data-urlencode 'fields=id,text,published_at,metrics'
```

## What public data cannot do

- Completion rates and audience demographics. Douyin keeps those for the account owner and for Xingtu. Play counts you can read per video with [Douyin video play count](/apis/douyin/videos/metrics/), $0.0025 each, and replies under a comment with [comment replies](/apis/douyin/comments/replies/list/).
- Anything private, or any action (posting, replying, liking).

## Which to use

Use the open platform when you build for your own accounts or your clients' accounts: replying to comments on your videos, publishing, reporting with full private metrics. It is the compliant path for that, and the data is richer. Use a public data API for everything outside your own accounts: competitors, creators you have not signed, keyword research. Many teams run both. See [competitor monitoring](/solutions/competitor-monitoring/) for the public side.

How to apply, the test-app quotas and the usage rules are on [Douyin Open Platform access and quotas](/answers/douyin-open-platform-api-access/); what 1,000 videos or comments cost is on [the Douyin per-1,000 page](/answers/douyin-api-cost-per-1000/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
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

- [抖音开放平台 OpenAPI: 抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (read 2026-11-12)
- [抖音开放平台 OpenAPI: 获取用户公开信息](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/get-account-open-info) (read 2026-11-12)

Updated 2026-12-18
