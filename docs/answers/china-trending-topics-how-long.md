Canonical page: https://okdata.online/answers/china-trending-topics-how-long/

# How long do trending topics stay on China's hot search lists?

> Two weeks of daily snapshots from five Chinese hot-search boards: how many entries survive to the next day on Weibo, Douyin, Bilibili, Kuaishou and Xiaohongshu, and what that means for timing.

**Short answer: **Usually less than a day, except on Xiaohongshu. In 14 daily snapshots of each board kept with okdata, not one of Weibo's 699 entries was still there in the next day's snapshot. About 1 in 50 carried over on Kuaishou, 5 on Douyin and 10 on Bilibili, while Xiaohongshu kept about a third of its roughly 18 entries. Reading all five boards once costs $0.045.

If you market to Chinese consumers from outside China, the hot-search boards (热搜/热榜) are where you see what everyone is talking about today. The practical question is how long you have: is a trend worth a post tomorrow, or is it already gone?

## What we measured

The open-source [china-trends](https://github.com/okdataapi/china-trends) repository saves each board once a day as a CSV, with English translations. We took the last 14 snapshots of each board and counted, for every pair of consecutive days, how many entries appeared in both.

| Board | Entries per snapshot | Still there next day (average) |
|---|---|---|
| Weibo | about 50 | 0 |
| Kuaishou | about 50 | 1 |
| Douyin | about 50 | 5 |
| Bilibili | about 50 | 10 |
| Xiaohongshu (RedNote) | about 18 | 6 |

Weibo snapshots ran from November 22 to December 5, 2026: 699 different entries, and none of the 13 consecutive-day pairs shared a single one. The only entry seen twice was the animated film 罗小黑战记 (The Legend of Hei), twelve days apart.

On Xiaohongshu the longest-lived entries were practical: "how to defog your car windows in winter" and a lifestyle topic about being silly with friends each appeared in 6 snapshots between November 17 and 22.

One caveat: each board is saved once a day (the day's last reading), so "still there" means present in the next day's snapshot, not on the board all day.

## What it means for timing

- **Weibo**: react the same day or not at all. A Weibo trend is news, and it's replaced overnight.
- **Douyin and Kuaishou**: nearly as fast. On Douyin a few entries, such as dance challenges, ran for two or three days; Kuaishou kept almost nothing.
- **Bilibili**: game and anime topics stick around longer, about one in five carries over.
- **Xiaohongshu**: tips and lifestyle topics last for days. There's time to make something considered.

## Reading the boards yourself

| Board | Endpoint | Price |
|---|---|---|
| Weibo | [Weibo hot search](/apis/weibo/trends/list/) | $0.0025 |
| Douyin | [Douyin hot list](/apis/douyin/trends/list/) | $0.0025 |
| Xiaohongshu | [Xiaohongshu trending](/apis/xiaohongshu/trends/list/) | $0.035 |
| Bilibili | [Bilibili trending](/apis/bilibili/trends/list/) | $0.0025 |
| Kuaishou | [Kuaishou hot list](/apis/kuaishou/trends/list/) | $0.0025 |

Reading every board hourly for a day costs $1.08. If a daily snapshot is enough, the china-trends CSVs are free to download, and our [hot-search pages](/tools/hot-search/) show each board live.

New accounts usually get $0.20 of free credit.

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page
- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/) `kuaishou.trends.list`: $0.0025 per call · about 51 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How long do topics stay on Weibo's hot search compared with Xiaohongshu and Douyin?](https://okdata.online/answers/weibo-hot-search-one-day-topics/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-12-07): 

- https://github.com/okdataapi/china-trends

Updated 2026-12-07
