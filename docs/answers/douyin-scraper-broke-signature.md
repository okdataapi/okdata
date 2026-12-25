Canonical page: https://okdata.online/answers/douyin-scraper-broke-signature/

# My Douyin scraper stopped working after a signature change. Should I fix it or switch to an API?

> When a Douyin scraper breaks on a_bogus, msToken or a retired endpoint: the cost of fixing it, the per-call cost of the same Douyin jobs, and how to decide.

**Short answer: **Fix it if someone on your team enjoys reverse-engineering Douyin's web signatures and your volume is very large; switch if you need the data working this week. On okdata the same jobs need no signature or cookie: Douyin search is $0.022 a call, a video by share link $0.0025, and comments $0.0025 a page of about 20.

Douyin's web endpoints expect signed requests and a set of cookies, and both change when Douyin ships new JavaScript. Open-source projects then break together. One downloader's users asked whether it was no longer maintained, since even fresh cookies did not help; another tool found a Douyin stats endpoint had simply been [retired](https://github.com/jackwener/OpenCLI/issues/2197). The fix is rarely one line, and the next break is a matter of time.

## Fixing: what it really takes

- Someone who can read obfuscated JavaScript and rebuild the signer, often for days.
- Fresh cookies and, for heavy use, accounts and proxies that are not yet flagged.
- Repeating that each time Douyin changes, with no warning of when.

That is reasonable for a team that collects at very large scale or treats it as core engineering. For a marketing report due Friday, it is the expensive option.

## Switching: what the same jobs cost

| Job | Endpoint | Price |
|---|---|---|
| Keyword search | [Douyin video search](/apis/douyin/videos/search/) | $0.022 per page of about 7 |
| One video from a share link | [Douyin video detail](/apis/douyin/videos/get/) | $0.0025 |
| Comments | [Douyin video comments](/apis/douyin/videos/comments/list/) | $0.0025 per page of about 20 |
| An account's videos | [Douyin account videos](/apis/douyin/users/videos/list/) | $0.0025 per page of about 20 |

A weekly report of 20 searches, 100 video lookups and 200 comment pages costs $1.19.

```bash
# A v.douyin.com share link goes straight in; no a_bogus, msToken or ttwid on your side
curl -G "https://api.okdata.online/v1/douyin/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://v.douyin.com/xxxxxx/'
```

## Before you switch

- Public data only. Anything your scraper read through a logged-in session, such as your own account's analytics, is not available here.
- When Douyin does not show a number publicly, it comes back null and `meta.unavailable` says so. The call is still a normal billed result.
- When the platform has trouble, you get `fetch_failed` or `busy` and can retry later. A call that reached the source is charged once, and a retry is a new call. The breakage becomes someone else's job to fix.

## The official route

Douyin's open platform works through [OAuth scopes the account owner grants](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-permission/get-access-code). If you only need data about accounts that will authorise your app, such as your own brand accounts, use it. For public data about other accounts, see how teams use these endpoints for [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/jackwener/OpenCLI/issues/2197

Updated 2026-11-12
