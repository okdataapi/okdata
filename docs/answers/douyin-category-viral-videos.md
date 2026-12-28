Canonical page: https://okdata.online/answers/douyin-category-viral-videos/

# How do I find viral Douyin videos in a product category?

> Search Douyin by a category keyword sorted by likes for likes, comments, author and date, then check top videos under a hashtag and the 24-hour boards. A real run on cat litter and the cost.

**Short answer: **Search the category word and sort by likes. okdata's Douyin video search with sort=most_liked returns about 7 videos a page for $0.022, with likes, comments, shares, saves, author and date; a hashtag ID from those videos then gives the hashtag's most-liked videos at $0.0025 a page. Searching 猫砂 (cat litter), the top video had 3.26 million likes: a kitten diary with a brand hashtag.

Douyin (抖音) is TikTok's sister app in China. Before entering a category, choosing creators or writing scripts, the first thing to look at is which videos in that category took off. The app can filter search by most liked, but you scroll one by one with no export and no record.

## Three ways in

| Approach | Endpoint | Price |
|---|---|---|
| Category keyword, sorted by likes | [Douyin video search](/apis/douyin/videos/search/) | $0.022 |
| Most-liked videos under a hashtag (sort=popular) | [Douyin hashtag videos](/apis/douyin/hashtags/videos/list/) | $0.0025 |
| 24-hour boards: small-account breakouts, like rate, completion, followers won | [Douyin video boards](/apis/douyin/videos/trending/) | $0.0025 |

Search `sort` takes relevance, latest or most_liked. The hashtag ID is in a video's hashtags or after `douyin.com/hashtag/`. Douyin does not publish play counts, so compare by likes, comments and saves.

## A real run: cat litter

On 29 November 2026 we searched 猫砂 by likes, one call, $0.02:

| Video | Posted | Likes | Comments |
|---|---|---|---|
| Kitten diary with a litter brand hashtag | 2026-10-09 | 3,255,968 | 27,384 |
| Recommending a cherry-blossom tea litter | 2026-03-19 | 130,720 | 1,645 |
| Comic litter-scooping clip | 2026-09-03 | 80,922 | 3,403 |
| Creator tests several litters | 2026-05-27 | 70,342 | 1,850 |
| Tofu, clay or cassava litter: which to pick | 2025-10-27 | 41,491 | 3,184 |

The top video had more than 20 times the likes of the second, and the product appears only in its hashtags. The other well-liked formats were tests and buying guides: a good brief for anyone entering the category.

## A weekly sheet

Put a few category words in a list, search by likes weekly, save to a sheet and watch which videos and creators move up. Through MCP it also works in Claude or Dify: ask "what formats do the 10 most-liked cat litter videos on Douyin use?". New accounts get free credit.

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin hashtag videos](https://okdata.online/apis/douyin/hashtags/videos/list/) `douyin.hashtags.videos.list`: $0.0025 per call · about 10 videos per page
- [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) `douyin.videos.trending`: $0.0025 per call · about 9 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Is there an API for the Douyin hot search list?](https://okdata.online/answers/douyin-hot-search-api/)
- [How do I find Douyin videos that went viral from small accounts?](https://okdata.online/answers/douyin-low-fan-viral-videos/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/douyin/videos/search/

Updated 2026-11-29
