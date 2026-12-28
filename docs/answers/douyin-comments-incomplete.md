Canonical page: https://okdata.online/answers/douyin-comments-incomplete/

# Why do I get fewer Douyin comments than the video's comment count shows?

> A Douyin video says 2,416 comments but your scraper returns 619. Where the rest go, how to check coverage, and what collecting the public ones costs.

**Short answer: **The counter on a Douyin video includes replies, and some comments are folded, hidden or deleted, so the number of public top-level comments is always lower. okdata returns every top-level comment Douyin serves, about 20 per page at $0.0025, each with its reply count, so you can check coverage: 2,000 comments cost $0.25.

The video shows 2,416 comments. Your export has 619 rows. The first instinct is that the scraper is broken, and sometimes it is: a failed signature or a block can end paging early with no error. But even a perfect collector will not reach 2,416, and it helps to know why before you chase a bug.

## Where the comments go

- **Replies count too.** Douyin's counter includes replies under comments. A video with 600 top-level comments and 1,800 replies shows 2,400.
- **Folded and hidden comments.** Douyin folds low-quality or reported comments, and creators can hide or delete them. Those are not served publicly.
- **Very large threads.** On videos with tens of thousands of comments, Douyin may stop serving top-level comments before the end.

## Check your coverage

[Douyin video comments](/apis/douyin/videos/comments/list/) returns top-level comments with a `replies` count on each. Sum `1 + replies` over everything you collected and compare it with `metrics.comments` from [video detail](/apis/douyin/videos/get/). If the two are close, you have everything public. If your sum is far lower and the last page still said `has_more: true`, your collection stopped early.

## Cost

| Comments collected | Calls | Cost |
|---|---|---|
| 620 (the example above) | 31 | $0.0775 |
| 2,000 | 100 | $0.25 |
| plus the video's counter | 1 | $0.0025 |

## Code for the check

```python
import os, requests

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
vid = "7301234567890123456"
total = requests.get(API + "/v1/douyin/get/video", headers=HEAD, params={"id": vid}, timeout=60).json()["data"]["item"]["metrics"]["comments"]

seen, params = 0, {"id": vid}
while True:
    body = requests.get(API + "/v1/douyin/list/video_comments", headers=HEAD, params=params, timeout=60).json()
    seen += sum(1 + (c["replies"] or 0) for c in body["data"]["items"])
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(f"covered {seen} of {total}")
```

Every page is a separate charge. A page that fails at the platform is charged too; resend it with the same cursor, which counts as a new call.

## If you need the replies themselves

This catalog lists top-level comments only. Reply text needs another tool: MediaCrawler and TikTokDownloader can collect replies with a logged-in account, and their issue trackers show that reply endpoints break more often than top-level ones. For most sentiment work, top-level comments weighted by likes and reply counts carry the signal. See [word-of-mouth analysis](/solutions/word-of-mouth/).

## Endpoints used

- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can ChatGPT or Claude watch a Douyin video? (2026)](https://okdata.online/answers/can-ai-watch-douyin-video/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I write a Claude Code skill that pulls Douyin comments or Xiaohongshu notes?](https://okdata.online/answers/agent-skill-social-media-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/cv-cat/DouYin_Spider/issues/21
- https://github.com/hulunfu/douyin-comments-crawler/issues/1

Updated 2026-11-12
