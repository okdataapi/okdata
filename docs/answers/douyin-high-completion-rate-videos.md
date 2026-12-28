Canonical page: https://okdata.online/answers/douyin-high-completion-rate-videos/

# How do I find Douyin videos with the highest completion rate?

> Douyin's completion-rate board, with plays, likes, creator followers and video length. Real run on Dec 5, 2026: 28 videos; all 20 with a length were under 30 seconds.

**Short answer: **Pull Douyin's highest-completion board. okdata's Douyin video boards with board=high_completion return about 9 videos a page for $0.0025, with caption, plays, likes and the creator's followers; view=full adds the video length and like rate. On December 5 we pulled 3 pages: of 28 videos, all 20 that had a length were under 30 seconds, with a median of 13.8 seconds, and the median creator had just 2,974 followers.

Douyin (抖音), TikTok's sister app in China, leans heavily on completion rate when deciding which videos to push: the more people who watch to the end, the wider a video travels. If you're making short video for the Chinese market, the quickest way to learn what holds attention there is to look at the videos with the best completion right now.

Douyin doesn't publish a video's completion rate, but it does rank videos by it on a daily board, which shows up in its creator tools and on Chinese analytics sites. There's no export and no history.

## Getting the board through an API

| What | Endpoint | Price |
|---|---|---|
| Highest completion, small-account breakouts, highest like rate, most followers won | [Douyin video boards](/apis/douyin/videos/trending/) | $0.0025 |

`board=high_completion` is the completion board. About 9 videos a page; pass the previous page's `page.next_cursor` for the next. With `view=full` you also get the video length (`ext.duration_ms`), like rate (`ext.like_rate`) and the followers each video brought in.

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_completion&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

Without code, our daily [Douyin boards archive](/tools/hot-search/douyin/) includes the completion board.

## Real run: December 5, 2026

Three pages, 28 videos, 3 calls for $0.0075:

| Metric | Result |
|---|---|
| Length (20 videos had one) | all under 30 seconds; median 13.8 s; 13 were 15 s or less |
| Creator followers | median 2,974; 16 under 10,000 |
| Plays | median 5.43 million |
| Like rate (likes ÷ plays) | median about 2.9% |

What stood out:

- **Short wins.** Not one was longer than 30 seconds.
- **Small accounts make it.** 16 of the 28 creators had fewer than 10,000 followers; the smallest had 87. Completion depends on the video, not the account.
- **Big accounts too.** The two most-played videos were two state media accounts posting the same news clip, a heavily modified e-motorbike taken into a school for a road-safety lesson. The board ranks completion, whatever the account size.
- **Pets, kids and everyday surprises**, judging by the captions.

## Using it

- **Study the first three seconds** of each video on the board: that's where people decide to stay.
- **Check your own lengths.** If your Douyin videos run past a minute, try a 15-second cut.
- **Read it with the [small-account board](/answers/douyin-low-fan-viral-videos/).** That one shows how small accounts break out; this one shows what people watch to the end. Topics on both are the ones to copy.

New accounts get $0.20 of free credit, enough to pull this board many times.

## Endpoints used

- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) `douyin.videos.trending`: $0.0025 per call · about 9 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Which Douyin videos gain creators the most followers?](https://okdata.online/answers/douyin-videos-most-followers-gained/)
- [How do I find Douyin videos with the highest like rate?](https://okdata.online/answers/douyin-high-like-rate-videos/)
- [How do I find Douyin videos that went viral from small accounts?](https://okdata.online/answers/douyin-low-fan-viral-videos/)
- [How do I find viral Douyin videos in a product category?](https://okdata.online/answers/douyin-category-viral-videos/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-12-05): 

- https://okdata.online/zh/tools/hot-search/douyin/

Updated 2026-12-05
