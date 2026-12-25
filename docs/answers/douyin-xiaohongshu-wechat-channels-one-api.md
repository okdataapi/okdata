Canonical page: https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/

# Is there one API for Douyin, Xiaohongshu and WeChat Channels data?

> Search Douyin, Xiaohongshu (RedNote) and WeChat Channels with one key and get posts back in one shape. What each search returns, where counts are missing, weekly cost and code.

**Short answer: **Yes. okdata searches all three with one key and returns every result as the same post object: Douyin video search $0.022 a page, Xiaohongshu note search $0.045 a page and WeChat Channels video search $0.095 a page. Channels search leaves likes and comments empty, so fetch the videos you keep with Channels video detail at $0.022 each. A weekly sweep of 5 keywords on all three, with counts for 20 Channels videos and the comments of the top 10 posts on each platform, costs $2.755.

A coffee brand wants one weekly sheet of what people posted about freeze-dried coffee (冻干咖啡) on Douyin, Xiaohongshu (RedNote) and WeChat Channels (视频号), with likes and comments side by side. Each platform's official open platform is its own application and review, built around accounts that log in and authorise your app (see [official APIs vs third-party data](/answers/official-api-vs-third-party-social-data/)). Popular open-source crawlers handle Douyin and Xiaohongshu, but Channels support was still an open feature request on one of them in November 2026. One data API with one key covers all three.

## The three searches

| Platform | Endpoint | Per page | Price |
|---|---|---|---|
| Douyin | [Douyin video search](/apis/douyin/videos/search/) | about 7 videos | $0.022 |
| Xiaohongshu | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | about 20 notes | $0.045 |
| WeChat Channels | [WeChat Channels video search](/apis/wechat_channels/videos/search/) | about 10 videos | $0.095 |

All three return the [post object](/docs/objects/post/): `id`, `url`, `text`, `published_at` in UTC, `author` and `metrics` with `likes`, `comments`, `shares` and `favorites`. A count a platform does not give is `null`, and `meta.unavailable` names the field and the reason. So one loop can write all three into the same columns.

## What one keyword returned

On November 23, 2026 we searched 冻干咖啡 once on each platform, first page, default order:

| | Douyin | Xiaohongshu | WeChat Channels |
|---|---|---|---|
| Results | 7 | 20 | 10 |
| Most likes on the page | 9,363 | 23,907 | none given |
| Likes, comments, shares, saves | yes | yes | null |
| Views | null | null | null |
| Author followers | yes | null | null |
| Oldest to newest | 2025-07-29 to 2026-06-23 | 2021-04-26 to 2026-11-19 | 2026-04-01 to 2026-11-11 |

Three things follow. Channels search gives text, author, date and cover but no counts, so call [WeChat Channels video detail](/apis/wechat_channels/videos/get/) with the search result's `export/…` ID for likes, comments, shares and saves. A page can come back short: Douyin gave 7, not 20. And the default order mixes in old posts, so for "this week" use `sort=latest` (Douyin, Xiaohongshu, Channels), Channels' `published_within=week`, or filter on `published_at`. Douyin plays are a separate call: [Douyin video play count](/apis/douyin/videos/metrics/), $0.0025.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SEARCH = {
    "douyin": "/v1/douyin/search/videos",
    "xiaohongshu": "/v1/xiaohongshu/search/notes",
    "wechat_channels": "/v1/wechat_channels/search/videos",
}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=90).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']}: {body['message']}")
    return body["data"]

rows = []
for platform, path in SEARCH.items():
    for post in call(path, query="冻干咖啡", sort="latest")["items"]:
        if platform == "wechat_channels":
            post = call("/v1/wechat_channels/get/video", id=post["id"])["item"]
        m = post["metrics"]
        rows.append([platform, post["published_at"], post["author"]["name"],
                     m.get("likes"), m.get("comments"), post["url"]])
```

Search in Chinese: 冻干咖啡 finds far more than "freeze-dried coffee". Agents can skip the code: add `https://api.okdata.online/mcp` as an MCP server (steps on the [MCP page](/mcp/)) and ask for the same table.

## A weekly sweep, priced

| Job | Calls | Cost |
|---|---|---|
| 5 keywords, 2 pages, on each of the three | 30 | $1.62 |
| Counts for the 20 Channels videos you keep | 20 | $0.44 |
| First comment page of the top 10 posts on each platform | 30 | $0.695 |
| The whole week | 80 | $2.755 |

Prices are in US dollars, prepaid by card, Alipay or WeChat Pay, and a new key comes with $0.20 of free credit.

## Tracking accounts instead of keywords

To follow competitors rather than a topic, list each account's newest posts: [Douyin account videos](/apis/douyin/users/videos/list/) ($0.0025 a page), [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/) ($0.035) and [WeChat Channels account videos](/apis/wechat_channels/users/videos/list/) ($0.045). Unlike Channels search, the account list carries likes, comments, shares and saves. Channels accounts are keyed by a `v2_…@finder` ID; [here is how to find it](/answers/wechat-channels-finder-id/).

## Related

- Counting the cost for many accounts: [tracking 50 competitor accounts every day](/answers/competitor-accounts-tracking-cost/)
- A written summary each morning: [AI daily report of competitors' posts](/answers/ai-competitor-daily-report/)
- Channels search in depth: [WeChat Channels videos with views, likes and comments](/answers/wechat-channels-video-search-likes-comments/)
- The use case: [competitor monitoring](/solutions/competitor-monitoring/)

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`: $0.095 per call · about 10 videos per page
- [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`: $0.022 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [WeChat Channels account videos](https://okdata.online/apis/wechat_channels/users/videos/list/) `wechat_channels.users.videos.list`: $0.045 per call · about 15 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [How to export WeChat Channels video comments and replies](https://okdata.online/guides/wechat-channels-video-comments/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Channels API in Python: videos and comments (2026)](https://okdata.online/guides/wechat-channels-api-python/)
- [How to get every video a WeChat Channels account has posted](https://okdata.online/guides/wechat-channels-user-videos/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)

## Sources

Where people asked this (read 2026-11-23): 

- https://github.com/NanmiCoder/MediaCrawler/issues/1008

Updated 2026-11-23
