Canonical page: https://okdata.online/answers/tiktokapi-emptyresponseexception/

# TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?

> Why the TikTokApi Python library returns EmptyResponseException, what to try first, and how to move video, profile, search and comment calls to a hosted TikTok API.

**Short answer: **EmptyResponseException means TikTok treated your automated browser session as a bot and sent back nothing. If you only need public data, a hosted API skips the browser, ms_token and proxies: okdata returns a video for $0.0025, a profile for $0.0025 and a search page of about 30 videos for $0.0025, each charged once however many times we retry it behind the scenes.

The script worked on your laptop on Friday. On Monday, running on a server, every `video.info()` and `user.info()` call ends in `EmptyResponseException: TikTok returned an empty response`. Nothing is wrong with your code. TikTokApi opens a headless browser through Playwright, and TikTok's bot detection decided that browser was not a person, so it answers with an empty body.

## Things to try before switching

The library's own message lists them, and they do help for small jobs:

1. Pass a fresh `ms_token` copied from the cookies of a logged-in browser.
2. Run with `headless=False`, or try `browser="webkit"`.
3. Use a residential proxy instead of a data-center IP, and slow down.

The catch is upkeep. Tokens expire, proxies cost money, and each TikTok front-end change can break things again. If the job is reading public numbers, not automating an account, you can drop the browser.

## The same calls without a browser

| TikTokApi | Endpoint | Price |
|---|---|---|
| `api.video(url=...).info()` | [TikTok video detail](/apis/tiktok/videos/get/) | $0.0025 |
| `api.user(username).info()` | [TikTok account profile](/apis/tiktok/users/get/) | $0.0025 |
| Keyword video search, a common feature request | [TikTok video search](/apis/tiktok/videos/search/) | $0.0025 per page |
| `video.comments()` | [TikTok video comments](/apis/tiktok/videos/comments/list/) | $0.0025 per page |
| `api.user(username).videos()` | [TikTok account videos](/apis/tiktok/users/videos/list/) | $0.0025 per page |
| `api.hashtag(name=...).videos()` | [TikTok hashtag videos](/apis/tiktok/hashtags/videos/list/) | $0.0035 per page |
| `api.trending.videos()` | [TikTok trending videos](/apis/tiktok/videos/trending/) | $0.005 per page |
| `video.bytes()` | [TikTok video files](/apis/tiktok/videos/media/get/) | $0.0025 |

Two differences to know. The trending feed is what TikTok shows a new user in one country, not anyone's personal For You page. Video files come back as links to download, not as bytes.

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        # every error says whether you were charged and whether a retry makes sense
        raise RuntimeError(f"{body['code']} charged={body['charged']} retry={body['retry']}")
    return body["data"]

video = call("tiktok/videos/get", url="https://www.tiktok.com/@scout2015/video/6718335390845095173")["item"]
author = call("tiktok/users/get", username=video["author"]["username"])["item"]
print(video["metrics"]["views"], video["metrics"]["likes"], author["followers"])
```

## What changes in your code

- Responses are plain JSON in one shape for every platform: `data.item` for one object, `data.items` plus `page.next_cursor` for lists. No async, no browser lifecycle.
- Errors come back as codes. `busy` and `fetch_failed` are worth retrying; `not_found` means the video or account is gone. When the call reached the platform, each of them is charged once like a normal call, and the error body says `charged: true` with the `amount`. The full table is on [errors](/docs/errors/).
- Field names differ from TikTok's raw JSON: `playCount` becomes `metrics.views`, `diggCount` becomes `metrics.likes`.

## When to stay with TikTokApi

Keep it if you run a few hundred requests a month from a home connection where it still works. It is free and open source. For research at scale with academic credentials, TikTok's Research API is the official route.

## Endpoints used

- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.users.get`: $0.0025 per call
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`: $0.0025 per call · about 10 videos per page
- [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/) `tiktok.hashtags.videos.list`: $0.0035 per call · about 20 videos per page
- [TikTok trending feed](https://okdata.online/apis/tiktok/videos/trending/) `tiktok.videos.trending`: $0.005 per call · about 15 videos per page
- [TikTok video files](https://okdata.online/apis/tiktok/videos/media/get/) `tiktok.videos.media.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [Can the TikTok Display API read other people's videos or comments?](https://okdata.online/answers/tiktok-display-api-other-accounts/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Hashtag posts API](https://okdata.online/roles/topics-posts-list/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/davidteather/TikTok-Api/issues/1242
- https://github.com/davidteather/TikTok-Api/issues/1116
- https://github.com/davidteather/TikTok-Api/issues/1049

Updated 2026-12-12
