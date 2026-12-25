Canonical page: https://okdata.online/answers/douyin-a-bogus-signature/

# What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?

> What Douyin's a_bogus (and X-Bogus) signature is, the three ways people generate it, why each breaks, and when you can skip signing entirely and still get public data.

**Short answer: **a_bogus is a signature Douyin's web client adds to API requests, computed by obfuscated JavaScript from the request and browser details; without a valid one, requests fail or come back empty. You only need it if you call Douyin's web API yourself: through okdata you get the same public data with an API key, at $0.022 per search page and $0.0025 per comment page.

If you have opened the network tab on douyin.com, you have seen it: every request to Douyin's web API carries an `a_bogus=` parameter, a long string that changes on each call. Copy a request without it, or with a stale one, and you get an empty body or a "request params" error. That is why "how is a_bogus generated?" is one of the most common questions in Douyin scraper projects.

## What it is

`a_bogus` is a request signature. Douyin's security script, heavily obfuscated JavaScript loaded by the page, computes it from the query string and body, the browser's user agent and environment, and the time. Its predecessor was `X-Bogus`. It travels with other tokens: `msToken`, the `ttwid` cookie and `verifyFp`/`s_v_web_id`. The server checks them together, so a correct signature with a bad cookie still fails.

## How people generate it

1. **Run Douyin's own script.** Extract the JavaScript and execute it in Node, often through Python's execjs. Accurate while it lasts, but a script update or a missing browser object breaks it.
2. **Port the algorithm.** Reimplement it in Python or Go by reading the deobfuscated code. Fast at runtime, but every algorithm change means reverse-engineering again.
3. **Let a real browser sign.** Drive Chromium with Playwright and let the page make the requests. The most robust, and the slowest and heaviest; it also brings captchas into play.

All three share a schedule you do not control: when Douyin ships a new version, signers stop working until someone repairs them.

## When you can skip it

You need a_bogus only if your code talks to Douyin's web API directly. If you need public data, search results, video details, comments, account videos, an API that maintains signing on its side removes the problem. With okdata these are ordinary HTTPS calls:

| What | Endpoint | Price |
|---|---|---|
| Keyword search | [video search](/apis/douyin/videos/search/) | $0.022 per page of about 7 |
| One video | [video detail](/apis/douyin/videos/get/) | $0.0025 |
| Comments | [video comments](/apis/douyin/videos/comments/list/) | $0.0025 per page |
| An account's videos | [account videos](/apis/douyin/users/videos/list/) | $0.0025 per page |

## The same request, no signature

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' \
  --data-urlencode 'sort=latest'
```

If a platform change does break an endpoint, you get `fetch_failed`, marked retryable, instead of a silent empty list. A call that reached the platform is charged once even then. See the [errors page](/docs/errors/).

## When you do need it

Anything done as a user, such as liking, commenting, reading your own favorites or private data, needs your own signed, logged-in session, and so do parameters the catalog does not expose. Open-source projects like TikTokDownloader, Douyin_TikTok_Download_API and MediaCrawler track the algorithm closely and are the best place to follow changes. For research workflows built on public data, see [content research](/solutions/content-research/).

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
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [My Douyin scraper stopped working after a signature change. Should I fix it or switch to an API?](https://okdata.online/answers/douyin-scraper-broke-signature/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/NEWJO123/dsh-douyin-scroll/issues/2

Updated 2026-11-19
