Canonical page: https://okdata.online/answers/douyin-search-captcha/

# Douyin search keeps showing a captcha or returning nothing. How do I get results?

> Why Douyin web search throws slider and image captchas at scrapers and quietly returns empty lists, and how to get keyword search results with no browser session at all.

**Short answer: **Douyin shows captchas to sessions it suspects are automated, and scrapers often turn that into an empty result list. Instead of solving captchas, request search through okdata: your code sends an API key and gets JSON, with no Douyin session to challenge, at $0.022 per page of about 7 videos.

Your keyword collector ran fine yesterday. Today it returns empty lists, no error. You open Douyin in the same browser profile and find a nine-grid image puzzle or a slider waiting on the search page. Douyin flagged the session, and until a person solves the challenge, search returns nothing useful. Tools rarely tell you this; they just report zero results. The lasting fix is to stop holding a Douyin session yourself and request search through an API.

People then ask how to bypass the captcha. Captcha-solving services and puzzle automation exist, but they are an arms race you pay for twice: once for the solver, again when Douyin changes the puzzle.

## Remove the session from your side

If what you need is public search results, there is no reason for your code to hold a Douyin session at all. With okdata, [Douyin video search](/apis/douyin/videos/search/) is a plain HTTPS call with an API key. You receive JSON or a clear error; never a puzzle.

| Daily job | Calls | Per day | Per 30 days |
|---|---|---|---|
| 5 keywords × 2 pages | 10 | $0.22 | $6.60 |
| 20 keywords × 3 pages | 60 | $1.32 | $39.60 |

## Telling empty from failed

```python
import os, requests

r = requests.get(
    "https://api.okdata.online/v1/douyin/search/videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "露营装备", "sort": "latest"},
    timeout=60,
)
body = r.json()
if body["code"] != "ok":
    print("failed, charged:", body["charged"], "retry:", body["retry"])
elif not body["data"]["items"]:
    print("Douyin genuinely has no results for this query")
else:
    print(len(body["data"]["items"]), "videos")
```

A failure is an error with a `retry` hint, and with `charged: true` and the `amount` when it reached the platform, so your pipeline never mistakes a block for "no videos today". The full list is on the [errors page](/docs/errors/).

## Limits

- Public results only; nothing that requires being logged in.
- Douyin decides how deep a keyword's results go. Split broad topics into narrower keywords.
- Search results carry engagement but not plays (`metrics.views` is usually null) and not the author's follower count.

## If you keep your own collector

Slow down, keep one consistent browser profile per account, run during daytime hours and stop at the first captcha rather than retrying into a longer block. MediaCrawler's issue tracker discusses a manual-solve-and-resume flow for exactly this case. For a hands-off daily keyword job, see [content research](/solutions/content-research/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [What are aweme_id and modal_id in Douyin links?](https://okdata.online/answers/douyin-aweme-id-modal-id/)
- [How do I export Douyin video comments for sentiment analysis?](https://okdata.online/answers/douyin-export-comments-sentiment/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/jiji262/douyin-downloader/issues/197
- https://juejin.cn/post/7514983928378228774

Updated 2026-11-12
