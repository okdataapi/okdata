Canonical page: https://okdata.online/answers/douban-ratings-reviews-outside-china/

# How can a studio or streaming team outside China see how Chinese viewers rate a film or series on Douban?

> Read a title's Douban score, short comments and long reviews from any country, with no Douban account. A real run on a 2026 drama shows how much the sort order changes the picture.

**Short answer: **Read Douban through an API instead of the website: okdata returns a title's score and rating count, its short comments with stars and likes, and its long reviews to callers in any country, with no Douban account. One page of short comments costs $0.035 for about 20 comments, so five pages sorted by popularity and five sorted newest first cost $0.35.

A European distributor is deciding how much to spend on a film's China release. A streaming service is weighing whether to license a Chinese drama for viewers abroad. Both end up on Douban, the site where Chinese audiences rate films and series out of 10 and leave thousands of short comments. Reading it by hand is slow, it is all in Chinese, and a report that goes to head office needs the same numbers again next week.

An API turns that into a repeatable job. Send a title's Douban ID, get the score, the rating count and pages of comments back as JSON, and let a script or an AI assistant build the table. Field names are in English; the comments stay in Chinese for your model to translate. Commenters are not named.

## What you can read

| You want | Endpoint | Price |
|---|---|---|
| Score, rating count, genres, cast, release date | [title details](/apis/douban/titles/get/) | $0.035 |
| Short comments with stars and likes, popular or newest first | [short comments](/apis/douban/titles/comments/list/) | $0.035 |
| Long reviews, popular or newest first | [long reviews](/apis/douban/titles/reviews/list/) | $0.035 |
| One long review in full | [review text](/apis/douban/reviews/get/) | $0.035 |
| What is hot this week | [hot series](/apis/douban/tv/trending/) and [hot films](/apis/douban/movies/trending/) | $0.035 |

The Douban ID is the number in a title's address, `movie.douban.com/subject/<id>/`, and the hot lists return it for every title they show.

## A real run: one drama, two sort orders

On the morning of 13 December 2026 we read River of No Return (两京十五日), a 26-episode costume drama set in the Ming dynasty that premiered in China on 20 November. It stood second on Douban's hot-series list with 6.5 out of 10 from 273,629 ratings. We pulled five pages of short comments sorted by popularity and five sorted newest first: ten calls, $0.35.

| Stars (Douban's label) | Popular, 5 pages (82 rated) | Newest, 5 pages (98 rated) |
|---|---|---|
| 5 (力荐, "must see") | 9 | 17 |
| 4 (推荐, "recommended") | 46 (56%) | 10 (10%) |
| 3 (还行, "it's okay") | 9 | 39 |
| 2 (较差, "poor") | 7 | 20 |
| 1 (很差, "very poor") | 11 | 12 |

- **The first page is the harshest.** Of the 18 rated comments on page one of the popular sort, 8 gave one or two stars. The most-liked of those, a single line saying the acting was the least of its problems, had 8,333 likes.
- **Pages two to five are mostly four stars.** 41 of the 64 rated comments there gave four stars. Those four-star comments had a median of 3,533 likes each and mostly discussed characters and plot rather than the cast.
- **The newest comments sit in the middle.** Three stars was the most common rating, 39 of 98, and the median comment had 137 likes.

Long reviews tell a third story. The first page of popular long reviews held 12 one-star and 7 five-star reviews out of 20, with a single four-star review in between. That page cost $0.035.

So a reception report built from one sort order is skewed in whichever direction that order leans. Sample both orders, read a page of long reviews, and keep the score and rating count as the anchor. One practical catch: popular-sort pages overlap as likes change, and 15 of the 100 popular comments we fetched appeared twice. Deduplicate by comment ID before you count.

## A weekly reception check for one title

1. Store the score and rating count from title details each week.
2. Pull three pages of popular and three of newest short comments, plus one page of popular long reviews, and deduplicate by ID.
3. Have your AI assistant translate the comments, group the praise and the complaints, and compare them with last week.

That comes to $0.28 per title per week. Only public data comes back, and every answer is a snapshot: keep `meta.fetched_at` next to the numbers in the report.

The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also ask in plain English: "How are Chinese viewers rating River of No Return this week, and what do they complain about?" For creator and video data on another Chinese platform, see [Bilibili data in English](/answers/bilibili-data-outside-china-english/). New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Douban title details](https://okdata.online/apis/douban/titles/get/) `douban.titles.get`: $0.035 per call
- [Douban short comments](https://okdata.online/apis/douban/titles/comments/list/) `douban.titles.comments.list`: $0.035 per call · about 20 reviews per page
- [Douban long reviews](https://okdata.online/apis/douban/titles/reviews/list/) `douban.titles.reviews.list`: $0.035 per call · about 20 reviews per page
- [Douban review full text](https://okdata.online/apis/douban/reviews/get/) `douban.reviews.get`: $0.035 per call
- [Douban hot TV series](https://okdata.online/apis/douban/tv/trending/) `douban.tv.trending`: $0.035 per call · about 20 results per page
- [Douban hot movies](https://okdata.online/apis/douban/movies/trending/) `douban.movies.trending`: $0.035 per call · about 20 results per page

## More about Douban Movie

- [Douban Movie API](https://okdata.online/apis/douban/)

## Sources

Where people asked this (read 2026-12-13): 

- https://github.com/duncanlang/Letterboxd-Extras/issues/29
- https://github.com/Technosoft2000/docker-calibre-web/issues/100

Updated 2026-12-13
