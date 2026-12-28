Canonical page: https://okdata.online/answers/weibo-hot-search-one-day-topics/

# How long do topics stay on Weibo's hot search compared with Xiaohongshu and Douyin?

> From 23 daily snapshots (Nov 12 to Dec 4, 2026): of 1,144 distinct Weibo hot searches, only 6 were on the board on more than one day. Xiaohongshu keeps 38%.

**Short answer: **Almost never more than a day on Weibo. In okdata's daily snapshots from Nov 12 to Dec 4, 2026, Weibo showed 1,144 distinct entries and only 6 appeared on two days; none appeared on three. Xiaohongshu kept 38% of its board from one snapshot to the next. Reading a board yourself costs $0.0025 a call.

Since Nov 12, 2026 okdata has saved each Chinese hot-search board once a day, usually around 14:10 UTC (22:10 in Beijing), and published the files as CSV. With 23 days in hand we counted how many entries on each board came back on a later day. Entries were matched by their exact text.

## The number: 6 of 1,144

| Board | Snapshots | Distinct entries | On 2+ days | Carried to next snapshot |
|---|---|---|---|---|
| [Weibo](/tools/hot-search/weibo/) | 23 | 1,144 | 6 | 0.2% |
| [Xiaohongshu](/tools/hot-search/xiaohongshu/) | 18 | 216 | 66 | 37.9% |
| [Bilibili](/tools/hot-search/bilibili/) | 23 | 928 | 216 | 19.8% |
| [Douyin](/tools/hot-search/douyin/) | 23 | 1,040 | 129 | 11.4% |
| [Kuaishou](/tools/hot-search/kuaishou/) | 23 | 1,135 | 24 | 2.0% |

Weibo's board of about 50 entries is effectively new every evening: only 6 entries were seen on two days, and none on three. Xiaohongshu is the opposite. Its list is shorter (about 19 entries) and slow: 手把手教你自制苹果糖 ("step by step: homemade candy apples") and two other entries were on it on 7 of the 18 days. On Douyin, the longest run was 4 days, by 雪化作泪滴 and 我就这样暴力长开.

Two caveats. One snapshot a day misses topics that rise and fall between captures, so the true number of Weibo topics is higher still. And Weibo often re-words a running story, so a story can outlive its wording; exact-text matching counts those as new entries.

## What it means if you track China trends

- **Weibo needs frequent reads.** A topic you didn't capture today is usually gone tomorrow. Polling [Weibo hot search](/apis/weibo/trends/list/) hourly costs $1.80 a month; see [an hourly Weibo archive](/answers/weibo-hot-search-hourly-archive/).
- **Xiaohongshu can be read daily.** Its board turns over slowly, so a daily read through [Xiaohongshu hot list](/apis/xiaohongshu/trends/list/) catches most of it for $1.05 a month.
- **Brand alerts should match keywords, not exact titles,** because of the re-wording above. See [Weibo brand alerts](/answers/weibo-hot-search-brand-alert/).

The CSVs are free to download from each board's page; the latest translated week is in our [weekly reports](/reports/).

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-12-04): 

- https://okdata.online/data/trends/weibo/2026-11-12.csv
- https://okdata.online/data/trends/weibo/2026-12-04.csv
- https://okdata.online/data/trends/xiaohongshu/2026-12-04.csv

Updated 2026-12-04
