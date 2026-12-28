Canonical page: https://okdata.online/answers/douyin-videos-most-followers-gained/

# Which Douyin videos gain creators the most followers?

> Douyin's follower-gain board: new followers per video, follow rate, plays and creator. Real run on Dec 7, 2026: 23 videos brought in 652,637 new followers.

**Short answer: **Douyin ranks videos by the followers they bring in on a daily board. okdata's Douyin video boards with board=high_follow return about 9 videos a page for $0.0025; view=full adds each video's new followers and follow rate (new followers ÷ plays). On December 7 we pulled 3 pages: 23 videos that together brought in 652,637 new followers, a median of 25,918 each, with a median follow rate of 1.35%.

Plenty of videos on Douyin (抖音), TikTok's sister app in China, get millions of plays and leave viewers who like and scroll on. Fewer make people follow the creator. If you're building an account for the Chinese market, those are the ones worth studying.

Douyin keeps a daily board ranking videos by the followers they won, with no export and no history.

## Getting the board through an API

| What | Endpoint | Price |
|---|---|---|
| Most followers won, small-account breakouts, highest like rate, highest completion | [Douyin video boards](/apis/douyin/videos/trending/) | $0.0025 |

`board=high_follow` is the follower board. About 9 videos a page; pass `page.next_cursor` for the next. With `view=full` you get new followers (`ext.new_followers`), follow rate (`ext.follow_rate`, new followers ÷ plays), like rate and video length.

```bash
curl "https://api.okdata.online/v1/douyin/videos/trending?board=high_follow&view=full" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

Without code, our daily [Douyin boards archive](/tools/hot-search/douyin/) includes the follower board.

## Real run: December 7, 2026

Three pages, 23 videos, 3 calls for $0.0075:

| Metric | Result |
|---|---|
| New followers | 652,637 in total; median 25,918 per video; top 86,669 |
| Follow rate (new followers ÷ plays) | median 1.35%, about 1.4 new followers per 100 plays |
| Plays | median 1.5 million |

What stood out:

- **The top follower-gainer wasn't the most-played video.** It brought 86,669 followers from 4.18 million plays; another video in the list had 5.48 million plays and won 59,644.
- **Anti-fraud videos win followers.** 4 of the top 13 were scam-awareness clips (反诈宣传), each bringing 24,000 to 57,000 new followers.
- **Series and lessons win followers**: an English grammar collection, episodes of a Journey to the West parody. One video makes you want the next.
- **A few videos explaining "how the Douyin algorithm works"** were on the board too, near the bottom.

The creator follower counts on the board may predate the surge; use `new_followers` for what each video brought in.

## Using it

- **Find topics that build an audience.** Save the board daily and look for themes that keep bringing big follower gains.
- **Benchmark your own videos**: new followers ÷ plays, against the 1.35% median.
- **Read it with the other boards**: [small-account breakouts](/answers/douyin-low-fan-viral-videos/) show how small accounts take off, [like rate](/answers/douyin-high-like-rate-videos/) shows what people enjoy, and this board shows what makes them follow.

New accounts get $0.20 of free credit, enough to pull this board many times.

## Endpoints used

- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) `douyin.videos.trending`: $0.0025 per call · about 9 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I find Douyin videos with the highest like rate?](https://okdata.online/answers/douyin-high-like-rate-videos/)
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

Where people asked this (read 2026-12-07): 

- https://okdata.online/zh/tools/hot-search/douyin/

Updated 2026-12-07
