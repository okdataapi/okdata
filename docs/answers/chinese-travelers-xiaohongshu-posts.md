Canonical page: https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/

# How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?

> Search Xiaohongshu (RedNote) for your destination, attraction or hotel from any country: each note's likes, saves, comments and date, plus what travelers ask in the comments, as JSON.

**Short answer: **Search Xiaohongshu through okdata with the Chinese name of your destination, attraction or hotel: each call returns about 20 public notes with likes, saves, comments and the date posted, from any country and without a Chinese account. A search costs $0.045 and a page of a note's comments $0.06. When we searched 冰岛 (Iceland) on 18 December 2026, 13 of the 20 most popular notes had been posted since October, and five new ones went up that morning.

Say you run a hotel in Reykjavik, sell ice-cave hikes, or market a whole country. Your Chinese guests very likely planned the trip on Xiaohongshu, the app sold abroad as RedNote: Rest of World reported in 2024 that many young Chinese travelers [consider it their go-to travel guide](https://restofworld.org/2024/xiaohongshu-southeast-asia-tourism/). What they post before and after the trip is public. The trouble is reading it. The team abroad usually doesn't read Chinese, and the app is hard to search at any volume without a Chinese phone number.

An API takes care of the access part. You send a keyword and get every note on the page back as JSON, which a script or an AI assistant can translate, sort and count.

## What to read, and what it costs

| What you want | Endpoint | Price |
|---|---|---|
| Notes about a place, most popular or newest first | [note search](/apis/xiaohongshu/notes/search/) | $0.045 |
| What people ask under a note | [note comments](/apis/xiaohongshu/notes/comments/list/) | $0.06 a page |
| The full text and pictures of one note | [note detail](/apis/xiaohongshu/notes/get/) | $0.045 |
| The same on Douyin, China's TikTok | [video search](/apis/douyin/videos/search/) and [video comments](/apis/douyin/videos/comments/list/) | $0.022 and $0.0025 |

Search the way travelers write. They type 冰岛, not Iceland, and they name sights the way Chinese guides do: Gullfoss is 黄金瀑布, the Golden Waterfall.

## What a real run looks like

On the morning of 18 December 2026 we searched 冰岛 twice, once by popularity and once by newest, and read the first page of comments on two notes. Four calls cost $0.21.

| | Most popular | Newest |
|---|---|---|
| Notes returned | 20 | 17 |
| Posted since 1 October 2026 | 13 | 17 |
| Posted that morning (Beijing time) | 0 | 5 |
| Videos | 15 | 3 |
| Median likes | 24,550 | 8 |

Three things in it matter to anyone marketing a destination:

- **Popular is not the same as relevant.** The most-liked note, posted on 7 October with 264,614 likes, was a family's travel vlog. Its top comment, with 45,951 likes, was about the family, not about Iceland. Another note in the top 20 was a fan video for a pop singer that only borrowed the hashtag. Filter on titles and hashtags, or have a model sort travel notes from the rest.
- **The newest notes show what people are doing now.** Most were photo posts, not videos. Three of the 17 titles were about the aurora and three about the blue ice caves; others named Gullfoss and whale watching, and one traveler was already looking for companions for a self-drive trip on 8 to 13 March. Eleven of the 17 had fewer than ten likes. Xiaohongshu's "newest" order is loose, though: the 17 notes ran from 19 November to 11:05 that morning, so keep each note's date and sort by it yourself.
- **The questions are in the comments.** A note about a three-hour hike to a blue ice cave on Vatnajökull, posted on 3 December, had 720 likes and 130 comments. Its 15 newest comments came in between 14 and 17 December. Xiaohongshu shows each commenter's IP location, and these came from ten Chinese provinces and cities and one from the United States. Three of the 15 were about the cold, one asking whether feet get cold on a three-hour hike. A tour operator can answer that in the trip description before anyone books.

## A weekly destination report

1. List eight to ten Chinese keywords: the destination, its main sights, the Chinese name of your hotel or tour, and the destination with words people use when planning, such as 攻略 (guide), 自驾 (self-drive) and 避雷 (what to avoid).
2. Search each one weekly by popularity and by newest. Keep note ID, title, date, likes, saves and comment count, and store every run so you can see the trend.
3. Drop notes that only borrow the name: fan videos, songs, memes.
4. For the notes with the most comments, read one or two pages of comments and pull out the questions and complaints.
5. Give the rows to your AI assistant to translate and write the weekly note in English.

Ten keywords searched both ways every week, plus ten pages of comments a week, comes to $6.00 a month. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so a marketer can also just ask: "What did Chinese travelers post about Gullfoss this week, and what did they ask?"

To look at one note before writing any code, paste its link into the free [RedNote comment export](/tools/xiaohongshu-comment-export/), which returns the first 30 comments without signing up. New accounts usually get $0.20 of trial credit to try the API.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [How do I use an LLM to find customer pain points in Douyin and Xiaohongshu comments?](https://okdata.online/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-12-18): 

- https://restofworld.org/2024/xiaohongshu-southeast-asia-tourism/

Updated 2026-12-18
