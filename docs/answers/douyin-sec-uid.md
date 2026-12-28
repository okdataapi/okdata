Canonical page: https://okdata.online/answers/douyin-sec-uid/

# How do I get a Douyin user's sec_uid from a profile link?

> What Douyin's sec_uid is, why API calls need it instead of the Douyin number, and how to get it from a profile link, a share link or any of the user's videos.

**Short answer: **Send the profile link or a v.douyin.com share link to the okdata Douyin account profile endpoint; the id it returns is the sec_uid, along with followers, likes and video count, for $0.0025. Any video or search result from that user also carries the sec_uid as author.id, so you often have it already.

Douyin knows each account by several identifiers. The Douyin number (抖音号) on the profile is the one people see and can change. The numeric `uid` is internal. The `sec_uid`, a long string starting with `MS4wLjABAAAA`, is what Douyin's web and app APIs use to fetch a profile or its videos, and it is what most tools ask for. Scrapers fail with "failed to extract sec_user_id" when a link format changes or a short link does not redirect the way they expect. The quickest way to get it is a profile lookup from any link to the account.

## Three ways to get it

1. **From a profile link.** Call [Douyin account profile](/apis/douyin/users/get/) with `url=https://www.douyin.com/user/MS4w...` (the sec_uid is already in the path) or with a v.douyin.com share link copied from the app's profile share button. The response `id` is the sec_uid.
2. **From one of their videos.** [Video detail](/apis/douyin/videos/get/) returns `author.id`, which is the author's sec_uid. Useful when all you have is a video link.
3. **From search.** Every [video search](/apis/douyin/videos/search/) result includes `author.id` as well.

## What you do with it

[Account videos](/apis/douyin/users/videos/list/) requires the sec_uid as `id`. So does calling the profile again later without a link.

| Step | Calls | Cost |
|---|---|---|
| Profile link to sec_uid and stats | 1 | $0.0025 |
| Then the latest 20 videos | 1 | $0.0025 |
| 100 accounts, both steps | 200 | $0.50 |

## Example

```bash
curl -G "https://api.okdata.online/v1/douyin/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://v.douyin.com/iAbCdEf/' \
  --data-urlencode 'fields=id,name,username,followers,posts'
```

`id` is the sec_uid, `username` the Douyin number shown in the app.

## Limits

- With only a nickname, use [Douyin account search](/apis/douyin/users/search/): each result carries the sec_uid as `id`, about 30 accounts for $0.0025. With only a Douyin number, open the profile in the app and use its share link, or find one of their videos.
- Converting a sec_uid to the numeric uid is not offered as a separate call; with `view=full` the profile response includes `ext.uid` when Douyin provides it.
- Banned or deleted accounts return `not_found`, which is still charged as one call.

## Alternatives

For one account, open it in a browser: the sec_uid is in the address bar after `/user/`. Open-source tools like TikTokDownloader extract it from links locally and are fine when they keep up with link formats. For tracking many accounts, see [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin account search](https://okdata.online/apis/douyin/users/search/) `douyin.users.search`: $0.0025 per call · about 30 accounts per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [My Douyin tool keeps saying the cookie is invalid. How do I stop depending on cookies?](https://okdata.online/answers/douyin-cookie-expired/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/streamneil/douyin-homepage-monitor-skill/issues/1
- https://github.com/linwenqiang/ai-workbench-3/issues/5

Updated 2026-12-12
