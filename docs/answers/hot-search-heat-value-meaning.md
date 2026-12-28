Canonical page: https://okdata.online/answers/hot-search-heat-value-meaning/

# Is the heat number on a hot search list a count of searches?

> What the heat value means on the Weibo, Douyin, Xiaohongshu and Bilibili hot lists: each platform's own score, never a plain search count. How to compare heat safely.

**Short answer: **No. On Weibo the heat number is a composite of searches, posts, reads and interaction; on Douyin it is the platform's own index; Xiaohongshu's score is what the app labels as people viewing; Bilibili's hot search heat is the platform's own score too, not a view count. okdata returns each as the heat field of its hot list, $0.0025 for the Weibo board, and the scales are not comparable across platforms.

A topic sits at the top of Weibo with 878,353 next to it, and a report quotes that as "878,353 searches". It is not. None of the four Chinese hot lists publishes a raw search count. Each prints a number of its own making, and the four numbers measure different things on different scales.

## What the number is on each platform

| Platform | What `heat` is | Range on a board we fetched on 11 November 2026 |
|---|---|---|
| Weibo hot search | Weibo's heat value. Weibo's 2021 rules give it as (search + discussion + spread) × interaction rate: searches, original posts and reposts, reads, and interaction on the results page | about 72,000 at #50 to 878,000 at #1 |
| Douyin hot search | Douyin's hot value. We could not find a public definition of how it is calculated | about 7.7 million to 11.6 million; the pinned first row has none |
| Xiaohongshu hot topics | The score the app shows as "N万人在看", people viewing the topic | about 18 million to 24 million |
| Bilibili hot search | Bilibili's own heat value, with no published formula. It is not a view count: at 17:23 on 18 December the 5th term had 1.468 million while the top video in a search for it had 378,000 views; neighbours in one reading are sometimes 1 apart, so it looks like a ranking score | in the 17:23 reading on 18 December: about 402,000 at #50, 1.63 million at #1 |
| Bilibili popular videos | Not a search list but a list of videos, from a separate endpoint ([Bilibili popular videos](/apis/bilibili/videos/trending/)): what counts there is each video's views, `metrics.views` | 363,000 to 4.63 million on the first page at 17:23 on 18 December |

Two more details change how you read rank. Since April 2026 Weibo also ranks on public reach, attention within a field and content quality, so a row can sit above one with more heat. And Weibo's 2021 rules describe two advertising slots below positions 3 and 6, marked 商; okdata removes promoted rows from the Weibo board.

## How to use heat without misreading it

- **Compare within one board.** Heat tells you how far ahead the top topic is of the tenth on the same platform at the same moment.
- **Compare over time on one platform.** Store every snapshot with `meta.fetched_at` and you can see a topic climb, peak and fade.
- **Across platforms, compare rank or share of the board's top row,** never raw heat. 878,000 on Weibo and 11 million on Douyin do not mean Douyin cares twelve times more.
- **Do not call it searches** in a report. "Weibo heat value" or "Douyin hot value" is accurate.

| Snapshot | Calls | Cost |
|---|---|---|
| All four boards once | 4 | $0.0425 |
| Weibo every hour for a day | 24 | $0.06 |
| All four, hourly for 30 days | 2,880 | $30.60 |

## Example

Fetch the four boards and express each row's heat as a share of its own board's top row, which is comparable:

```python
import os, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BOARDS = {
    "weibo": "https://api.okdata.online/v1/weibo/list/trends",
    "douyin": "https://api.okdata.online/v1/douyin/list/trends",
    "xiaohongshu": "https://api.okdata.online/v1/xiaohongshu/list/trends",
    "bilibili": "https://api.okdata.online/v1/bilibili/list/trends",
}

for name, url in BOARDS.items():
    body = requests.get(url, headers=H, params={"fields": "rank,name,heat"}, timeout=60).json()
    if body["code"] != "ok":
        print(name, body["code"]); continue
    rows = [r for r in body["data"]["items"] if r.get("heat")]
    top = max(r["heat"] for r in rows)
    for r in rows[:5]:
        print(f"{name:<12} #{r['rank']:<3} {r['heat'] / top:6.1%}  {r['name']}")
```

## Limits

- `heat` can be null, for example on Douyin's pinned row. Keep the row; its rank still counts.
- The platforms change their formulas without notice, as Weibo did in 2026. Long time series should note the date of any known change.
- Rank comes from the board's own order. The [hot list tools](/tools/hot-search/weibo/) show the same boards in a browser, and the [Weibo hot search endpoint](/apis/weibo/trends/list/) page lists every field.

To keep a history of any board, see [building a Douyin hot search history](/answers/douyin-hot-search-history/) and [one API for China's hot lists](/answers/china-hot-lists-one-api/).

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How long do topics stay on Weibo's hot search compared with Xiaohongshu and Douyin?](https://okdata.online/answers/weibo-hot-search-one-day-topics/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

- [IT之家: Weibo publishes its hot search rules and heat formula (2021-08-23)](https://www.ithome.com/0/570/872.htm) (read 2026-11-12)
- [IT之家: Weibo hot search ranking adds three dimensions (2026-04-29)](https://www.ithome.com/0/944/983.htm) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://github.com/justjavac/weibo-trending-hot-search/issues/14
- https://github.com/vikiboss/60s/issues/49
- https://www.v2ex.com/t/1195988

Updated 2026-12-18
