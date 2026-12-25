Canonical page: https://okdata.online/answers/douyin-creator-all-videos/

# How do I get all the videos from a Douyin account?

> List every public video on a Douyin creator's profile, newest first, with likes, comments, shares and saves, from a profile link. Steps, code and cost.

**Short answer: **Look the account up once from its profile link to get its sec_uid and video count, then page through the okdata Douyin account videos endpoint, about 20 videos per call at $0.0025. An account with 400 videos takes 20 pages; with the profile lookup that is $0.0525.

You want a competitor's entire Douyin catalog in a sheet: every video, when it went up, what it said and how it performed, to see what they double down on. Tools that read the profile page often return only the first screen, stop after one page, or miss the newest uploads. Two API calls do it: look the profile up once, then page through its video list.

## Two calls

1. **[Account profile](/apis/douyin/users/get/)** with `url=` set to the profile link (`douyin.com/user/...` or a v.douyin.com share link). You get `id`, the account's sec_uid, plus followers, total likes and `posts`, the number of videos.
2. **[Account videos](/apis/douyin/users/videos/list/)** with that `id`. Each page holds about 20 videos, newest first, with ID, link, caption, publish time, likes, comments, shares, saves and hashtags. Pass `page.next_cursor` back until `page.has_more` is false.

## Cost per account

| Videos on the profile | Calls | Cost |
|---|---|---|
| 100 | 1 + 5 | $0.015 |
| 400 | 1 + 20 | $0.0525 |
| 20 competitors, first page weekly for a year | 1,040 | $2.60 |

## Script

```python
import os, requests

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
prof = requests.get(API + "/v1/douyin/get/user", headers=HEAD,
                    params={"url": "https://www.douyin.com/user/MS4wLjABAAAA..."}, timeout=60).json()["data"]["item"]

videos, params = [], {"id": prof["id"]}
while True:
    body = requests.get(API + "/v1/douyin/list/user_videos", headers=HEAD, params=params, timeout=60).json()
    videos += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(prof["name"], len(videos), "of", prof["posts"])
```

## Gotchas

- The video list needs the sec_uid (`MS4wLjABAAAA...`), not the short Douyin number shown in the app. The profile call converts a link into it.
- Pinned videos may come first regardless of date; sort by `published_at` if order matters.
- Private, friends-only and deleted videos are not public, so the list can end below the `posts` count.
- Play counts are not published for other people's videos; `metrics.views` is usually null.

## Alternatives

TikTokDownloader and Douyin_TikTok_Download_API download the video files of an account with your own cookie and suit archiving. Douyin's open platform returns videos only for accounts that authorize your app, which works for your own accounts or clients. For watching several competitors on a schedule, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [My Douyin tool keeps saying the cookie is invalid. How do I stop depending on cookies?](https://okdata.online/answers/douyin-cookie-expired/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/jiji262/douyin-downloader/issues/155
- https://github.com/yt-dlp/yt-dlp/issues/2120

Updated 2026-11-12
