Canonical page: https://okdata.online/answers/douyin-api-cost-per-1000/

# How much do 1,000 Douyin videos or comments cost through an API?

> What 1,000 Douyin comments, creator videos or keyword-search results cost through okdata, from a real run on 18 Dec 2026, next to Douyin's official platform and other kinds of service.

**Short answer: **On okdata, 1,000 Douyin comments cost $0.125 (20 a page at $0.0025), 1,000 videos from creators' feeds cost $0.125, and 1,000 keyword-search results cost $3.146 because a search page holds only 7 videos; Douyin's own Open Platform lists no per-call price, puts its video search behind a separate permission and has no endpoint for any video's comments or any creator's feed, so there is no official price to set against these. The page sizes come from a real run on 18 December 2026: 7 videos per search page, 20 comments and 20 creator videos per page.

Teams outside China usually budget Douyin data the same way they budget TikTok: so much per 1,000 videos, so much per 1,000 comments. The catch is page size. A Douyin keyword-search page returns far fewer videos than a comment page returns comments, so two endpoints with similar prices can differ several times over per 1,000 items. Every count below comes from a real run on 18 December 2026.

## What 1,000 Douyin videos and comments cost

| Job | Douyin's official API | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| Videos from a keyword search | Video search needs a separate permission (Douyin vertical video search, external); a test app is capped at 100 calls a day per scope; no per-call price is listed | $0.022 | 7 | $3.146 (143 calls) |
| A creator's videos | The OpenAPI list has no endpoint that pages through any creator's videos | $0.0025 | 20 | $0.125 (50 calls) |
| Comments on a video | The OpenAPI list for mobile and web apps has no endpoint for the comments of any video, and the usage rules forbid building a data service | $0.0025 | 20 | $0.125 (50 calls) |

Per 1,000 = price per call ÷ items per call × 1,000, rounded up to whole calls. At 7 videos a search page, $0.022 ÷ 7 × 1,000 is about $3.14; in whole pages that is 143 calls, or $3.146.

The official column is based on Douyin's [video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) permission, the [test-app daily caps](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test), the [OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) and the [usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec), all read on 18 December 2026. Access steps and quotas are on [How do you get Douyin Open Platform API access?](/answers/douyin-open-platform-api-access/).

## How other kinds of service bill

| Kind of service | How it bills | Working out 1,000 items | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A fixed price per request; one request returns one page | price per call ÷ items a page really returns × 1,000 | How many items a page really returns (a Douyin search page holds far fewer than a comment page); whether search, comments and creator feeds are priced differently |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls or credits | monthly fee ÷ the items the allowance yields when fully used | The real unit price rises with every call you leave unused; how many calls or items one credit buys |
| Pay-per-result scraping platforms | A price per result returned, often quoted per 1,000 results, sometimes plus run time | the quoted rate per 1,000 results, plus run time, proxy or other add-on charges | Any minimum charge per run; how retries and pagination are counted; whether comments stop after the first few pages |

To compare fairly, convert every option to a cost per 1,000 items, run one page of the same keyword and the same video on each, and count what actually comes back.

## How we counted

On 18 December 2026 we called each endpoint once with a test key, counted the `items` in the response and read the charge from `meta.billing.amount`:

- Video search for 露营装备 ("camping gear"): 7 videos, charged $0.022.
- Video comments: page one for the most-commented video in that search, which had 19,492 comments: 20 comments, charged $0.0025.
- Creator videos: page one of the same creator's feed: 20 videos, charged $0.0025.

Prices in the table follow the live catalog; the item counts are what that day returned and can shift when Douyin changes its pages.

## Try it

```bash
curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=7630380483565686066
```

`id` is the video's aweme_id. For the next page, send the response's `next_cursor` back as `cursor`. The endpoint pages are [Douyin video comments](/apis/douyin/videos/comments/list/), [Douyin video search](/apis/douyin/videos/search/) and [Douyin account videos](/apis/douyin/users/videos/list/). A new key comes with $0.20 of trial credit, enough to try a few pages of each.

## Related

- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](/answers/douyin-open-platform-api-access/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](/answers/social-media-comments-cost-per-1000/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](/answers/social-media-posts-cost-per-1000/)
- [Douyin data APIs compared](/compare/douyin-data-apis/)

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [My Douyin scraper stopped working after a signature change. Should I fix it or switch to an API?](https://okdata.online/answers/douyin-scraper-broke-signature/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [Douyin Open Platform: OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (read 2026-12-18)
- [Douyin Open Platform: Douyin video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (read 2026-12-18)
- [Douyin Open Platform: test apps and permissions FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) (read 2026-12-18)
- [Douyin Open Platform: capability application and usage rules](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list

Updated 2026-12-18
