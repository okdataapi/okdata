Canonical page: https://okdata.online/answers/china-hot-lists-one-api/

# Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?

> Pull Weibo hot search, Bilibili hot search, Douyin hot search and Xiaohongshu hot topics with one key and one row shape. Cost per snapshot and a merge script.

**Short answer: **Yes. okdata serves four hot lists with one API key and the same row shape (rank, name, heat, link): Weibo hot search, Bilibili hot search, Douyin hot search and Xiaohongshu hot topics. One snapshot of all four costs $0.0425, and hourly snapshots for 30 days cost $30.60.

A brand team in Shanghai wants one screen at 9 am: what is trending on Weibo, Bilibili, Douyin and Xiaohongshu, side by side, so the social editor can decide whether to jump on anything before lunch. Each platform has its own list, its own page format and its own blocking habits. With okdata it is four calls with the same key, and every row comes back in the same shape.

## The four lists

| List | Endpoint | Rows per call | Price |
|---|---|---|---|
| Weibo hot search | [weibo.trends.list](/apis/weibo/trends/list/) | about 50 | $0.0025 |
| Bilibili hot search | [bilibili.trends.list](/apis/bilibili/trends/list/) | about 50 | $0.0025 |
| Douyin hot search | [douyin.trends.list](/apis/douyin/trends/list/) | about 50 | $0.0025 |
| Xiaohongshu hot topics | [xiaohongshu.trends.list](/apis/xiaohongshu/trends/list/) | about 20 | $0.035 |

Every row has `rank`, `name`, `heat` and `url`. None of the four takes a parameter.

## Cost of a routine

| Routine | Cost |
|---|---|
| One snapshot of all four | $0.0425 |
| Three a day for 30 days | $3.825 |
| Hourly for 30 days | $30.60 |

If cost matters, check the price column and poll the dearer boards less often. Xiaohongshu topics change more slowly than Weibo hot search anyway, so a few snapshots a day is plenty there.

## Merge them in Python

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BOARDS = {
    "weibo": "/v1/weibo/list/trends",
    "bilibili": "/v1/bilibili/list/trends",
    "douyin": "/v1/douyin/list/trends",
    "xiaohongshu": "/v1/xiaohongshu/list/trends",
}

rows = []
for platform, path in BOARDS.items():
    body = requests.get(API + path, headers=H, timeout=60).json()
    if body["code"] != "ok":
        print(platform, body["code"], body["message"])  # one board down should not sink the rest
        continue
    rows += [{"platform": platform, **r} for r in body["data"]["items"][:10]]

for r in rows:
    print(f"{r['platform']:<12} #{r['rank']:<3} {r['name']}  heat={r['heat']}")
```

The same four calls work from an AI assistant through the [MCP server](/mcp/), if you would rather ask in plain words for a morning summary.

## Differences to keep in mind

- `heat` means something different on each platform: each one computes its own value. Compare ranks across platforms, not heat.
- Weibo's list comes back with promoted entries removed. Xiaohongshu's list is the set of topics the app suggests to creators, which is closer to a content calendar than a news feed.
- On Bilibili's hot search, `name` is a search term; some are close to the title of one video that is taking off. For the videos themselves, use [Bilibili popular videos](/apis/bilibili/videos/trending/).
- There is no history endpoint. Save each snapshot if you want to chart how long a topic stayed on a board.

## Free alternatives

Open-source aggregators like DailyHotApi and RSSHub cover these boards and many more (Zhihu, Baidu, Toutiao, Kuaishou, none of which are in this catalog), and they cost nothing if you host and maintain them. They suit a team that wants dozens of sources and has someone to keep the scrapers alive. The [trend research guide](/solutions/trend-research/) shows how to go from a hot topic to the posts and comments behind it.

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How long do topics stay on Weibo's hot search compared with Xiaohongshu and Douyin?](https://okdata.online/answers/weibo-hot-search-one-day-topics/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/imsyy/DailyHotApi/issues/110
- https://github.com/DIYgod/RSSHub/issues/12148

Updated 2026-12-18
