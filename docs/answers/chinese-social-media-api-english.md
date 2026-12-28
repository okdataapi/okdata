Canonical page: https://okdata.online/answers/chinese-social-media-api-english/

# Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?

> Search Douyin, Weibo and Bilibili with one key from any country: English field names and docs, one JSON shape for all three, posts in Chinese for your model to translate. A real IKEA run.

**Short answer: **Yes: okdata searches Douyin, Weibo and Bilibili with one API key from any country and returns every result in the same JSON, with English field names, docs and error messages. The posts stay in Chinese, as their authors wrote them, so your model translates them. One keyword on all three platforms costs $0.027 for a page from each: 10 Douyin videos, 10 Weibo posts and 20 Bilibili videos in our run.

A home furnishing brand in Europe wants a Monday note for head office: what people in China said about it last week on Douyin, Weibo and Bilibili. The team has no Chinese phone numbers, reads no Chinese, and runs its tools on servers in Frankfurt. It needs one API it can call from there, with keys its engineers can read.

okdata works that way. Each platform has its own search, and the answers share one shape: `title`, `text`, `published_at`, `url`, `author`, `metrics` and `hashtags`, with `lang` set to `zh` on Chinese text. The docs and error messages are in English as well. Only the content stays in Chinese, because that is what people in China wrote, and a model translates it in one step.

## Why the official routes do not fit

- **Douyin.** The Douyin Open Platform serves apps that act for users who log in and grant access, so it does not return other creators' videos, and its keyword video search sits behind a separate permission. See [what Douyin's open platform returns](/answers/douyin-open-platform-api/).
- **Weibo.** The free endpoints return only posts by users who authorized your app. Keyword search is part of a paid commercial data API for approved companies. See [Weibo's official API in 2026](/answers/weibo-official-api-2026/).
- **Bilibili.** The web API that scripts use answers servers with risk-control errors (-412) and signed parameters, and its best-known community documentation was archived in January 2026. See [why Bilibili search returns -412](/answers/bilibili-search-api-412-error/).

For Xiaohongshu and WeChat's official routes, and one keyword searched on nine platforms side by side, see [Chinese social media data APIs: how to choose](/compare/chinese-social-media-data-apis/).

## What each platform gives you

| Platform | Each item | Endpoint | Price |
|---|---|---|---|
| Douyin | Short video: title, hashtags, likes, comments, shares, saves | [video search](/apis/douyin/videos/search/) | $0.022 a page |
| Weibo | Post: text, images, likes, comments, reposts | [post search](/apis/weibo/posts/search/) | $0.0025 a page |
| Bilibili | Video: title, views, likes, comments, saves | [video search](/apis/bilibili/videos/search/) | $0.0025 a page |

Each search takes `query` and `sort`, and `sort=latest` puts the newest first on all three. What people say underneath comes from [Douyin comments](/apis/douyin/videos/comments/list/), [Weibo comments](/apis/weibo/posts/comments/list/) and [Bilibili comments](/apis/bilibili/videos/comments/list/). Douyin search leaves plays out (`metrics.views` is null), so read them for the videos that matter with the [play count endpoint](/apis/douyin/videos/metrics/) at $0.0025 a video.

## A real run: IKEA on all three

On 15 December 2026 at 11:38 Beijing time we searched 宜家, IKEA's Chinese name, once on each platform with the default sort: relevance on Douyin and Bilibili, "hot" on Weibo. Three calls returned 40 items.

| Platform | Items | Posted in the last 30 days | Oldest |
|---|---|---|---|
| Douyin | 10 videos | 5 | June 2025 |
| Weibo | 10 posts | 3 | May 2026 |
| Bilibili | 20 videos | 8 | October 2018 |

- **Douyin shows the store.** Four videos were buying advice, from "Things worth buying at IKEA" (515,011 likes) to "Why IKEA's big furniture isn't worth buying" (6,794 likes, 4,746 saves). Two showed where to take photos in the store, and two were tagged Christmas.
- **Weibo carries the news.** All three posts from the past week were about Punch, a young macaque at a zoo in Japan who became famous clinging to an IKEA plush orangutan, and whose death was reported that week. The first post shared IKEA Philippines' tribute. A brand team would not think to search for that story; a sweep on the brand name finds it.
- **Bilibili keeps videos alive for years.** Guides from 2023 still rank high: "If you must buy IKEA, watch this first" had 921,218 views and 1,528 comments. A video from last December on IKEA's 118-yuan Christmas buffet had 1,190,350 views, and it is December again. The newest analysis, posted on 13 December, asked why big stores are losing their pull in China. It had 612 views, so it is worth reading again in a week.

The default sorts favor what is popular, so old posts sit next to new ones. For a weekly note, sort by latest and drop anything older than your last run.

## From Chinese posts to an English note

Hand the items to your model with an instruction like "Translate titles and posts into English, keep the Chinese next to each quote, and group them into praise, complaints and news." Filter before you translate, and ask only for the fields you need with `fields`; both save tokens.

Search in Chinese. The run above used 宜家, not IKEA, so let your model list the Chinese names of your brand and products before the first call.

## A weekly note, priced

1. Once a week, search your brand's Chinese name and two product names on each platform, newest first.
2. Keep `url`, `published_at`, `title` or `text`, and `metrics`; drop items from before your last run.
3. Read a page of comments under the five items with the most engagement on each platform.
4. Hand it all to your model for the English note.

Three keywords on three platforms once a week cost $0.324 a month. The comment pages add $0.15. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also ask: "What did Douyin, Weibo and Bilibili say about IKEA this week? Answer in English."

For one platform in depth, see [Douyin data in English](/answers/douyin-data-outside-china-english/) and [Bilibili data in English](/answers/bilibili-data-outside-china-english/). To catch new posts on a keyword every day, see [Weibo keyword monitoring](/answers/weibo-keyword-monitoring/). New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) `weibo.posts.comments.list`: $0.0025 per call · about 20 comments per page
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/) `douyin.videos.metrics`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Is there an MCP or API version of MediaCrawler for AI agents?](https://okdata.online/answers/mediacrawler-mcp-for-ai-agents/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [What rate limits does a social data API have, and how should I handle 429 errors?](https://okdata.online/answers/social-data-api-rate-limits-429/)
- [How much budget does a student need for social media data for a thesis?](https://okdata.online/answers/social-media-data-budget-for-thesis/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)

## Sources

Where people asked this (read 2026-12-15): 

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search
- https://open.weibo.com/wiki/%E5%BE%AE%E5%8D%9AAPI
- https://github.com/SocialSisterYi/bilibili-API-collect

Updated 2026-12-15
