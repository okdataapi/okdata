Canonical page: https://okdata.online/answers/kuaishou-hot-list-api/

# How do I get Kuaishou's hot list through an API?

> Kuaishou's hot list, 50 trending topics plus the pinned one, with rank, heat and search link, no Kuaishou login. A real run from 29 November 2026, price, and how to find the videos.

**Short answer: **okdata's Kuaishou hot list returns the board's 50 trending topics plus the pinned one, about 51 entries with rank, heat and Kuaishou search link, for $0.0025 a call and no Kuaishou login. Hourly polling is $0.06 a day. Feed a topic to Kuaishou video search to see the videos behind it.

Kuaishou (快手) is China's second-largest short-video app after Douyin, and its audience skews toward smaller cities and rural areas. That shows on its hot list (热榜): local sports leagues, village events and everyday life rank where Douyin or Weibo would put celebrities. If you are tracking lower-tier China, or brands selling there, Kuaishou's board tells you things the others don't. The app has no public API for it and the web version often asks for a login.

## What you get

Call [Kuaishou hot list](/apis/kuaishou/trends/list/) with no parameters:

- `rank`: position, including the pinned entry at the top
- `name`: the topic, in Chinese
- `heat`: heat score
- `url`: the Kuaishou search page for the topic

It is a shared snapshot at most 10 minutes old. Preview it on the [live Kuaishou hot list](/tools/hot-search/kuaishou/).

## A real run

On 29 November 2026 one call returned 51 entries for $0.002. The pinned top entry, a rural revitalisation slogan, had a heat of 13,019,264; second, the national civil-service exam starting that day, had 13,018,495. The top seven were all just above 13 million, then rank 8 dropped to 11,566,503 and rank 51 sat at 9,097,681. Three regional events made the top 15: a Hunan provincial football semi-final, a "village Super Bowl" music contest and a cup final in Atushi, Xinjiang. None of them appeared on Baidu's board the same day.

## From topic to videos

| Need | Endpoint | Price |
|---|---|---|
| The hot list | [Kuaishou hot list](/apis/kuaishou/trends/list/) | $0.0025 |
| Videos for a topic | [Kuaishou video search](/apis/kuaishou/videos/search/) | $0.022 |

Pass `name` as the search query to get the videos, plays and likes behind a topic, and see which creators are driving it.

## Archiving

Poll hourly, store each board with a timestamp, and after a few days you can see which topics trend only on Kuaishou and how long they last. To line it up against Douyin, Weibo and Baidu, see [China's hot lists from one API](/answers/china-hot-lists-one-api/). New accounts get free credit.

## Endpoints used

- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/) `kuaishou.trends.list`: $0.0025 per call · about 51 board entries per page
- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) `kuaishou.videos.search`: $0.022 per call · about 10 videos per page

## More about Kuaishou

- [Kuaishou API](https://okdata.online/apis/kuaishou/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How can a team outside China get Kuaishou creator and video data?](https://okdata.online/answers/kuaishou-data-outside-china-english/)
- [How do I search Kuaishou videos by keyword and export their comments?](https://okdata.online/answers/kuaishou-search-export-comments/)
- [What is a Kuaishou video ID, and how do I use a v.kuaishou.com link?](https://okdata.online/answers/kuaishou-video-id-short-link/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Kuaishou hot list: today’s list](https://okdata.online/tools/hot-search/kuaishou/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/kuaishou/trends/list/

Updated 2026-11-29
