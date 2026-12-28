Canonical page: https://okdata.online/answers/douyin-low-fan-viral-videos/

# How do I find Douyin videos that went viral from small accounts?

> Douyin's small-account breakout board, with plays, likes and creator followers. Real run on Dec 4, 2026: 23 videos, median creator 9,227 followers, median 245,000 likes.

**Short answer: **Pull Douyin's small-account breakout board. okdata's Douyin video boards with board=low_fan return about 9 videos a page for $0.0025, each with caption, plays, likes, the creator's name and follower count, and pages you can save as a spreadsheet. On the afternoon of December 4 we pulled 3 pages: 23 videos whose creators had a median of 9,227 followers (the smallest 1,168) and a median of 245,000 likes, 33 times their follower count.

Douyin (抖音) is TikTok's sister app in China. Its "低粉爆款" (low-follower breakout) board shows videos that went viral even though the creator has few followers. For anyone studying the Chinese market, these are the most useful viral videos to look at: the topic and the content did the work, not an existing audience. For brands looking for creators, these creators usually haven't raised their rates yet.

The board is visible inside Douyin's creator tools and on Chinese analytics sites, but only as a page to scroll, with no export and no history.

## Getting the board through an API

| What | Endpoint | Price |
|---|---|---|
| Small-account breakouts, highest like rate, highest completion, most followers won | [Douyin video boards](/apis/douyin/videos/trending/) | $0.0025 |
| Videos for a keyword, sorted by likes | [Douyin video search](/apis/douyin/videos/search/) | $0.022 |

`board=low_fan` is the small-account board (and the default); the others are `high_like`, `high_completion` and `high_follow`. About 9 videos a page; pass the previous page's `page.next_cursor` for the next.

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=low_fan" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

Without code, our [Douyin small-account board](/tools/hot-search/douyin/videos-low-fan/) shows the same list every day, with each day archived.

## Real run: December 4, 2026

Three pages, 23 videos after removing duplicates, 3 calls:

| Metric | Median | Range |
|---|---|---|
| Creator followers | 9,227 | 1,168 to 61,043 |
| Plays | 7.99 million | 1.95 to 21.6 million |
| Likes | 245,000 | 57,000 to 806,000 |
| Likes ÷ creator followers | 33x | 2.8x to 190x |

12 of the 23 creators had fewer than 10,000 followers. The biggest multiple was a video with a one-line caption from a creator with 3,250 followers: 617,000 likes, 190 times the follower count.

What stood out:

- **Mostly pets and everyday comedy**: a "flying" poodle, cat reaction memes, a dog licking its owner. Very little product content.
- **Ranked by the last 24 hours, not by upload date**: these videos were posted between November 27 and December 2; some took five days to break out.
- **Not unusually high engagement**: the median like-to-play rate was about 2.9%. These videos were pushed to a large audience, not loved by a small one.

## Using it

- **Save it daily.** The board changes every day; a few weeks of snapshots show which topics keep coming back.
- **Shortlist creators.** A small creator with one breakout video is worth a look; check the rest of their videos with search to see if it repeats.
- **Filter for your category.** The board isn't split by category, so filter by caption and hashtags, or use [video search](/apis/douyin/videos/search/) sorted by likes for your keyword.

New accounts usually get $0.20 of free credit, enough to pull this board many times.

## Endpoints used

- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) `douyin.videos.trending`: $0.0025 per call · about 9 videos per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I find viral Douyin videos in a product category?](https://okdata.online/answers/douyin-category-viral-videos/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-12-04): 

- https://okdata.online/zh/tools/hot-search/douyin/videos-low-fan/

Updated 2026-12-04
