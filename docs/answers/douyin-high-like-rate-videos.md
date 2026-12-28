Canonical page: https://okdata.online/answers/douyin-high-like-rate-videos/

# How do I find Douyin videos with the highest like rate?

> Douyin's like-rate board: likes per play, with plays, creator followers and length. Real run on Dec 6, 2026: 27 videos, median like rate 7.3%, the lowest 4.9%.

**Short answer: **Like rate is likes divided by plays, and Douyin ranks videos by it on a daily board. okdata's Douyin video boards with board=high_like return about 9 videos a page for $0.0025, with plays, likes and the creator's followers; view=full adds the like rate itself and the video length. On December 6 we pulled 3 pages: 27 videos with a median like rate of 7.3% and none below 4.9%. Two other boards from the same endpoint, pulled the two days before, had medians around 2.9%.

Plays tell you how many people saw a video; like rate (likes ÷ plays) tells you how many of them cared. On Douyin (抖音), TikTok's sister app in China, it's one of the simplest ways to tell a video people enjoyed from one the algorithm merely pushed. That matters when you're studying content for the Chinese market, or vetting creators before paying them.

The Douyin app doesn't show like rates, and play counts aren't shown everywhere either. Douyin does rank videos by like rate on a daily board, but with no export and no history.

## Getting the board through an API

| What | Endpoint | Price |
|---|---|---|
| Highest like rate, small-account breakouts, highest completion, most followers won | [Douyin video boards](/apis/douyin/videos/trending/) | $0.0025 |

`board=high_like` is the like-rate board. About 9 videos a page; pass the previous page's `page.next_cursor` for the next. With `view=full` you get the like rate (`ext.like_rate`), video length (`ext.duration_ms`) and the followers each video brought in, already calculated.

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_like&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

Without code, our daily [Douyin boards archive](/tools/hot-search/douyin/) includes the like-rate board.

## Real run: December 6, 2026

Three pages, 27 videos, 3 calls for $0.0075:

| Metric | Result |
|---|---|
| Like rate | median 7.3%, lowest 4.9%, highest 11.8%; 4 above 10% |
| Creator followers | median 2,327; 17 under 10,000 |
| Plays | median 4.89 million, lowest 1.85 million |
| Length (21 videos had one) | median about 17 seconds, longest 2 min 46 s |

For comparison, the [small-account board](/answers/douyin-low-fan-viral-videos/) and the [completion board](/answers/douyin-high-completion-rate-videos/), pulled from the same endpoint the two days before, both had a median like rate around 2.9%. On this board, about 7 in every 100 viewers liked the video.

What stood out:

- **Small accounts again.** 17 of the 27 creators had fewer than 10,000 followers; the top like rate, 11.8%, came from a creator with 247 followers.
- **Not only short videos.** Most ran under 20 seconds, but a 2-minute school talent-show clip made it too.
- **Pets, kids, dance covers and school life**, judging by the captions.

## Using it

- **As a topic tracker.** Save the board daily; after a few weeks the recurring themes are obvious.
- **As a creator filter.** A creator whose videos average under 3% like rate is mostly being scrolled past; above 5% is worth a closer look.
- **As a benchmark** for your own videos: likes ÷ plays, against this board's 4.9% floor.

New accounts get $0.20 of free credit, enough to pull this board many times.

## Endpoints used

- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) `douyin.videos.trending`: $0.0025 per call · about 9 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Which Douyin videos gain creators the most followers?](https://okdata.online/answers/douyin-videos-most-followers-gained/)
- [How do I find Douyin videos with the highest completion rate?](https://okdata.online/answers/douyin-high-completion-rate-videos/)
- [How do I find Douyin videos that went viral from small accounts?](https://okdata.online/answers/douyin-low-fan-viral-videos/)
- [How do I find viral Douyin videos in a product category?](https://okdata.online/answers/douyin-category-viral-videos/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-12-06): 

- https://okdata.online/zh/tools/hot-search/douyin/

Updated 2026-12-06
