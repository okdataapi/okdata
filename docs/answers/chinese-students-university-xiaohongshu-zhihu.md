Canonical page: https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/

# How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?

> Search Xiaohongshu (RedNote) and Zhihu for your university's Chinese name from any country: each post's likes, saves, comments and date as JSON: what applicants ask, and who they compare you with.

**Short answer: **Search Xiaohongshu (RedNote) and Zhihu through okdata with your university's Chinese name and the nickname students use: a RedNote search returns 20 notes with likes, saves, comments and the date posted for $0.045, and a Zhihu search returns up to 20 answers and articles with upvotes and comments for $0.0025, from any country and with no Chinese account. When we searched 曼彻斯特大学 (the University of Manchester) on 20 December 2026, the 20 newest RedNote notes covered just 22 hours, while Zhihu's 16 most upvoted posts had all been written between 2015 and 2023.

Chinese students write about their universities every day, mostly in two places. On Xiaohongshu (RedNote) they post offers, exam tips, campus how-tos and graduation photos. On Zhihu they argue, sometimes for years, about whether a degree is worth it back home. An admissions or international recruitment team outside China rarely sees either: nearly everything is in Chinese, the web versions show little without logging in, and the apps give you one scrolling feed with nothing to export or count.

Reading both through one API gets around that. Search a name, get every result back as JSON with its likes or upvotes, saves, comments and date, and let a script or an AI assistant sort and translate them.

## What to call

| Step | Endpoint | Price |
|---|---|---|
| Newest or most popular RedNote notes for a name, 20 a page | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | $0.045 |
| What students ask under one note | [note comments](/apis/xiaohongshu/notes/comments/list/) | $0.045 |
| One note in full, with its images | [note details](/apis/xiaohongshu/notes/get/) | $0.045 |
| Zhihu answers and articles, by relevance, newest or most upvoted | [Zhihu search](/apis/zhihu/posts/search/) | $0.0025 |
| Every answer to one Zhihu question | [question answers](/apis/zhihu/questions/answers/list/) | $0.0025 |

A RedNote search result carries the note's link, title, the start of its text, likes, saves, comments and date. A Zhihu result carries the question it answers, the full text, upvotes, comments, saves and date.

## What a real run looks like

On 20 December 2026 we searched both sites for 曼彻斯特大学, the Chinese name of the University of Manchester: RedNote newest first and most popular, Zhihu by relevance, newest and most upvoted. To compare, we ran one RedNote and one Zhihu search for 爱丁堡大学 (the University of Edinburgh). Seven calls cost $0.145.

| University of Manchester | Xiaohongshu (RedNote) | Zhihu |
|---|---|---|
| Newest results | 20 notes posted within 22 hours (11:26 on 19 December to 09:21 on 20 December, Beijing time) | 6 of 18 posted since 1 November, none with more than 2 upvotes |
| Most popular results | 15 of 20 posted in 2026 | All 16 written between 2015 and 2023 |
| Top result | A 2023 post saying you can get in with poor grades: 3,226 likes, 1,491 saves | A 2020 answer to "Which Chinese university is Manchester equal to?": 1,204 upvotes |

What an admissions team would take from it:

- **Zhihu asks where you stand.** 13 of the 17 most relevant Zhihu posts were about standing. Six were about where Manchester ranks, five of them against Chinese universities, and seven about whether its degrees are "水" (soft) or poorly regarded back home. One question, "Which Chinese university is Manchester equal to?", held three of the 17 places, and a 2020 answer to it topped the most-upvoted list. Edinburgh's search came out the same, 13 of 17: seven on how it is regarded in China, six weighing it against other universities.
- **RedNote is this week.** Of the 20 newest notes, seven were about January exams and coursework, two of them tutoring offers that named course codes. Six were for applicants and new students: offers, choosing between universities ("Manchester or Birmingham for an AI master's?") and the 2027 term dates. Five were graduation posts. Across both sites, students weighed Manchester against Birmingham, Edinburgh, King's College London, UNSW and a university in Dublin.
- **Guides get saved, jokes get liked.** Among the 20 most popular notes, practical how-tos were saved about as often as they were liked: a pre-arrival checklist (1,091 likes, 1,248 saves), a guide to free printing on campus (334 likes, 378 saves) and a list of campus toilet door codes (200 likes, 283 saves). A meme video about the textiles course had 1,666 likes and 165 saves.
- **Universities are on RedNote too.** The Students' Union's note announcing its own Xiaohongshu account, from May 2025, is still among Manchester's 20 most popular.

## Things to know before you build a report

- Search the name students actually write. Twelve of Manchester's 20 newest note titles said 曼大 and only three spelled out 曼彻斯特大学; Edinburgh's notes also used 爱大, 爱宝, 小堡 and UoE. Run the full name and the nickname, and deduplicate by note ID.
- Newest first is not a strict timeline. Eighteen of Edinburgh's 20 newest notes were posted between 27 November and 20 December, but two from 3 and 5 November sat in the middle of the list. Run the search daily and keep only notes newer than your last run.
- Expect sellers. Tutoring services and study-abroad agents post under university names on both sites: two of Manchester's 20 newest notes and one of its newest Zhihu articles offered tutoring. Tag them before you count what students think.
- A search result shows only the start of a note's text. When one matters, read it with [note details](/apis/xiaohongshu/notes/get/) or pull its comments.

## A weekly report for an admissions team

1. Every day, search RedNote newest first for your Chinese name and your nickname, one page each, and keep the new notes.
2. Once a week, search Zhihu by relevance and by newest for the full name and the nickname, and read new answers on the top questions with [question answers](/apis/zhihu/questions/answers/list/).
3. Tag each post: applications and offers, choosing between universities, accommodation and arrival, exams and coursework, graduation, sellers.
4. Hand the tagged rows to your AI assistant to translate and summarise.

Two RedNote searches a day and four Zhihu searches a week come to $2.74 a month. For what Chinese travelers post about a destination, see [how a tourism board sees Chinese travelers' RedNote posts](/answers/chinese-travelers-xiaohongshu-posts/). The calls also work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can ask: "What did Chinese students post about us on RedNote this week, and which universities did they compare us with?"

A new key comes with $0.20 of trial credit to try it.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Zhihu search](https://okdata.online/apis/zhihu/posts/search/) `zhihu.posts.search`: $0.0025 per call · about 20 posts per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/) `zhihu.questions.answers.list`: $0.0025 per call · about 20 posts per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-20): 

- https://www.zhihu.com/question/351946615
- https://www.xiaohongshu.com/search_result?keyword=%E6%9B%BC%E5%BD%BB%E6%96%AF%E7%89%B9%E5%A4%A7%E5%AD%A6

Updated 2026-12-20
