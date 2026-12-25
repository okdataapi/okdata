Canonical page: https://okdata.online/answers/cache-social-media-api-results/

# How long should I cache social media API results to avoid paying twice?

> Cache lifetimes that fit social data (profiles, Xiaohongshu note details, comments, Weibo hot lists), what each saves per call, and a small file cache in Python.

**Short answer: **Cache by how fast the data changes: account profiles for a day to a week, post text indefinitely (refresh only the metrics you need), comments on posts older than a week for days, and hot lists not at all, since each snapshot is its own record. The biggest saving is on per-object calls: a dashboard that re-fetches 200 Xiaohongshu notes on each of 50 daily page views spends $450.00 a day on okdata, against $9.00 with a one-day cache.

Paying twice for the same data usually happens by accident: a dashboard that calls the API on every page load, a nightly job that refetches everything, a notebook re-run during analysis. A small cache in front of your calls fixes all three. The only real decision is how long each kind of data may sit before you fetch it again.

## Lifetimes that fit social data

| Data | Endpoint | Changes | Suggested cache |
|---|---|---|---|
| Account profile, followers | [Douyin account profile](/apis/douyin/users/get/) | slowly | 1 to 7 days |
| Post text and images | [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) | almost never | keep indefinitely |
| Post metrics | same call | fast at first, then slowly | hours in the first week, then days |
| Comments on posts older than a week | [TikTok video comments](/apis/tiktok/videos/comments/list/) | slowly | days; re-check only the first page |
| Hot lists | [Weibo hot search](/apis/weibo/trends/list/) | within hours | do not cache; store each snapshot |
| Search results | per query | depends on the keyword | your monitoring interval |

The prices tell you where caching pays most. [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) is $0.045 per note, so 1,000 repeat lookups waste $45.00. A Douyin profile is $0.0025; for cheap lookups like that, a cache also keeps big jobs clear of rate limits.

## A small file cache

```python
import hashlib, json, os, pathlib, time, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
CACHE = pathlib.Path(".okcache"); CACHE.mkdir(exist_ok=True)

def cached(path, ttl_seconds, **params):
    key = hashlib.sha256(json.dumps([path, params], sort_keys=True).encode()).hexdigest()
    f = CACHE / key
    if f.exists() and time.time() - f.stat().st_mtime < ttl_seconds:
        return json.loads(f.read_text())
    body = requests.get(f"https://api.okdata.online{path}", headers=H, params=params, timeout=60).json()
    if body["code"] == "ok":
        f.write_text(json.dumps(body, ensure_ascii=False))
    return body

profile = cached("/v1/douyin/get/user", 3 * 86400, id="MS4wLjABAAAA...")
```

Only successful responses are cached, so an error never sticks.

## Two things that are not your cache

- **Idempotency keys.** Resending the same request with the same `Idempotency-Key` within 24 hours replays the stored result for free. That protects retries; it is not a general cache across different requests.
- **`meta.cached`.** The service may answer from a short-lived cache of its own and says so in each response. You should not count on it for savings.

For a monitoring setup that only pays for what is new, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/742545
- https://github.com/vladkens/twscrape/issues/268

Updated 2026-11-12
