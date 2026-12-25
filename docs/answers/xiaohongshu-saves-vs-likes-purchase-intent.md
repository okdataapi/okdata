Canonical page: https://okdata.online/answers/xiaohongshu-saves-vs-likes-purchase-intent/

# On Xiaohongshu (RedNote), are saves or likes the better sign that people want to buy?

> Likes on RedNote measure mood; saves (收藏) mark notes people plan to act on. How to rank notes by saves per like for product research, with a real run on 74 popular winter-heating notes.

**Short answer: **Saves are the closer sign. People like a note that moves them and save one they plan to come back to, so sort by saves per like, not by likes. In a December 2026 run on the 74 most popular Xiaohongshu notes for electric blankets and heaters, the median note had 0.47 saves per like and only one had more saves than likes: a DIY heater made from a farm heat lamp. okdata returns likes, saves, comments and shares for every note in a keyword search; one page of about 20 notes costs $0.045.

If you research a product category on Xiaohongshu from outside China, the obvious move is to sort notes by likes. That tells you what people enjoyed reading. It does not tell you what they intend to buy or copy.

The app has a second counter for that: 收藏, the save button. A like is a reaction. A save puts the note in the user's collection so they can find it again, which people do with buying guides, recipes, set-ups and hacks they mean to try.

## What a real run showed

On 4 December 2026 we ran the open-source [xiaohongshu-keyword-monitor](https://github.com/okdataapi/xiaohongshu-keyword-monitor) script for two keywords, 电热毯 (electric blanket) and 取暖器 (heater), sorted by popularity, two pages each. Four calls returned 80 rows, 74 unique notes.

| Note | Likes | Saves | Saves per like |
|---|---|---|---|
| A real photo of Sam's Club's fake fireplace | 8,797 | 1,671 | 0.19 |
| Grandpa brings out his ten-year-old electric blanket | 7,845 | 352 | 0.04 |
| A pig-farm heat lamp makes a better heater | 6,612 | 7,446 | 1.13 |

The two most liked notes are mood: a cosy product photo and a family story. The heat-lamp note is a cheap hack people want to copy, and it is the only one of the 74 with more saves than likes. It also had 3,430 shares. Across all 74, the median was 0.47 saves per like.

Comments tell a third story. A giveaway post recruiting free testers for a heater had 404 likes and 668 comments, because entering the draw meant commenting. Treat comment counts on giveaway notes as entries, not interest.

## How to use the ratio

- **Product research**: search the category, then sort by saves per like. The notes at the top show which problems and fixes people are bookmarking.
- **Creator selection**: compare a creator's notes by saves per like, not just likes. A creator whose posts get saved drives action.
- **Content planning**: notes with high saves per like are usually guides, comparisons and how-tos. That's the format to brief.

Every note in a [keyword search](/apis/xiaohongshu/notes/search/) comes back with `metrics.likes`, `metrics.favorites` (saves), `metrics.comments` and `metrics.shares`. One page of about 20 notes costs $0.045; two keywords at two pages each, as above, cost $0.18. To follow one note over time, read it by ID with [note detail](/apis/xiaohongshu/notes/get/) ($0.045); to compare a creator's own notes, list them with [user notes](/apis/xiaohongshu/users/notes/list/).

The script appends every run to a CSV, so running it daily shows which notes keep gaining saves. No Xiaohongshu account or Chinese phone number is needed, and new accounts get $0.20 of free credit to try it.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [How do I get all the original images from a Xiaohongshu note?](https://okdata.online/answers/xiaohongshu-note-images-api/)
- [How do I tell video notes from image notes on Xiaohongshu?](https://okdata.online/answers/xiaohongshu-note-type-video-image/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-04): 

- https://github.com/okdataapi/xiaohongshu-keyword-monitor

Updated 2026-12-04
