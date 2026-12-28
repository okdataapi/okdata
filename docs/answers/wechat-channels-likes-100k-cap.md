Canonical page: https://okdata.online/answers/wechat-channels-likes-100k-cap/

# Why do WeChat Channels likes stop at 100,000+, and how do you compare viral videos?

> Past 100,000, likes and saves on WeChat Channels (视频号) read 100,002, so they cannot rank viral videos; shares stay exact. A real run, what to compare instead, and the cost.

**Short answer: **Rank them by shares. Past 100,000, likes and saves on WeChat Channels come back as 100,002, which only says "over 100,000", while shares stay exact. Of the 10 hottest videos for 灌香肠 (homemade sausages) that okdata pulled on December 10, 2026, nine had likes of 100,002 and eight had saves of 100,002 too; their shares ran from 169,576 to 885,060. One search page and a detail call for each of the 10 videos cost $0.315.

WeChat Channels (视频号) is the short-video feed built into WeChat, and its videos travel mostly by being forwarded into chats and family groups. That shows in the numbers. Pull the hottest videos for a keyword, sort them by likes, and most of the list ties at exactly 100,002.

## Ten hot videos, nine tied on likes

On December 10, 2026 we searched 灌香肠 (making sausages at home, a December ritual in much of China) with [WeChat Channels video search](/apis/wechat_channels/videos/search/) sorted by `popular`, then read each of the 10 results with [video detail](/apis/wechat_channels/videos/get/). Sorted by shares:

| Posted | Shares | Likes | Saves | Comments |
|---|---|---|---|---|
| 2024-06-19 | 885,060 | 100,002 | 100,002 | 11,053 |
| 2024-09-07 | 717,929 | 100,002 | 100,002 | 14,602 |
| 2024-11-17 | 667,823 | 100,002 | 100,002 | 7,937 |
| 2024-06-08 | 523,468 | 100,002 | 100,002 | 7,015 |
| 2024-11-29 | 440,263 | 100,002 | 100,002 | 4,849 |
| 2024-07-31 | 343,325 | 100,002 | 100,002 | 3,385 |
| 2021-10-31 | 337,275 | 100,002 | 100,002 | 1,341 |
| 2025-12-05 | 237,112 | 96,502 | 73,802 | 2,065 |
| 2024-06-13 | 172,897 | 100,002 | 100,002 | 3,499 |
| 2025-08-27 | 169,576 | 100,002 | 92,202 | 4,722 |

What the table says:

- **Likes can't rank these.** Nine of the ten read 100,002, the ceiling: a video there might have 100,003 likes or three million. Saves hit the same ceiling on eight.
- **Shares are exact, and they spread five-fold**, from 169,576 to 885,060. They are the only count that separates the top of the list.
- **Shares dwarf comments.** The ten add up to 4,494,728 shares and 60,468 comments, 74 shares for every comment. The same keyword on Douyin, first page of the most-liked sort (7 videos), gave 9.8 shares per comment, and its most-shared video had 204,441.
- **Old videos keep ranking.** The list runs from 2021 to 2025. One account posted the same caption, word for word, on 2024-11-17, 2024-11-29 and 2025-12-05, and all three are in the top 10, with 1,345,198 shares between them.

## What to compare instead

- **Sort by shares.** Keep likes and saves as second columns and treat 100,002 as "over 100,000", not as a number: flag rows where `likes >= 100000` so they are never averaged as if they were exact.
- **Use likes only below the ceiling.** Under 100,000 they still tell videos apart.
- **Read comments last.** Most viewers forward a Channels video without commenting.
- **Expect no views.** WeChat Channels doesn't publish view counts, so no call returns them.
- **Re-read the counts on a schedule** to see which videos are still being forwarded. [Video stats](/apis/wechat_channels/videos/metrics/) is cheaper than video detail; its counts can be a few hours old.

## Example

```bash
# 1. search: about 10 videos a page, export/… IDs, no counts yet
curl -s -G "https://api.okdata.online/v1/wechat_channels/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=灌香肠" --data-urlencode "sort=popular"
# 2. pass each data.items[].id to video detail for likes, comments, shares and saves
curl -s -G "https://api.okdata.online/v1/wechat_channels/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=export/…"
```

Then sort by `metrics.shares` and flag the rows where `metrics.likes` is 100,000 or more. Search IDs expire, so read the details soon after searching.

## Cost

| Plan | Calls | Cost |
|---|---|---|
| 1 keyword, top 10 with counts | 11 | $0.315 |
| 5 keywords, top 10 each, weekly for 4 weeks | 220 | $6.30 |
| 10 known videos, counts re-read daily for 30 days | 300 | $6.60 |

New accounts usually get $0.20 of trial credit.

## Endpoints used

- [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`: $0.095 per call · about 10 videos per page
- [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`: $0.022 per call
- [WeChat Channels video stats](https://okdata.online/apis/wechat_channels/videos/metrics/) `wechat_channels.videos.metrics`: $0.022 per call

## More about WeChat Channels

- [WeChat Channels API](https://okdata.online/apis/wechat_channels/)
- [How to export WeChat Channels video comments and replies](https://okdata.online/guides/wechat-channels-video-comments/)
- [WeChat Channels API in Python: videos and comments (2026)](https://okdata.online/guides/wechat-channels-api-python/)
- [How to get every video a WeChat Channels account has posted](https://okdata.online/guides/wechat-channels-user-videos/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [How do I search WeChat Channels videos by keyword and get their views, likes and comment counts?](https://okdata.online/answers/wechat-channels-video-search-likes-comments/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How do I export comments from WeChat Channels videos?](https://okdata.online/answers/wechat-channels-export-comments/)
- [What is a WeChat Channels account ID (v2_…@finder), and why doesn't the sph ID work?](https://okdata.online/answers/wechat-channels-finder-id/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Post metrics API](https://okdata.online/roles/posts-metrics/)

## Sources

Where people asked this (read 2026-12-10): 

- https://www.36kr.com/p/1191584935266825
- https://www.woshipm.com/?p=4432247

Updated 2026-12-10
