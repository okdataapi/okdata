Canonical page: https://okdata.online/answers/hongguo-short-drama-trending-data/

# How can I see which Chinese short dramas are trending on Hongguo, and what viewers say about them?

> Read Hongguo's hot lists for live-action, AI-made and animated short dramas, its release calendar with reservation counts, and likes, comments and reviews by episode, from any country, as JSON.

**Short answer: **Read Hongguo's own lists through okdata's Hongguo endpoints, starting with series by genre (/v1/hongguo/list/category_series): hottest or newest first, for live-action, AI-made or animated dramas, each series with its heat figure, rating, episode count and genre tags, from any country and with no Hongguo account. A page of 24 series costs $0.016. The release calendar adds the 100 upcoming series with the most reservations, and likes and comments for each of the first five episodes cost $0.0035 an episode.

Hongguo (红果短剧) is a free short-drama app in China. Its series run to dozens, sometimes hundreds, of short vertical episodes, and new ones come out every week. A short-drama app or studio outside China that licenses, remakes or dubs Chinese titles wants to know the same things every week. Which new series are working? Which stories and tropes keep coming back? What is due next, and how many people are waiting for it? What do viewers like or hate about the hits?

Hongguo shows no play counts. It does show a heat figure, a rating, likes and bookmarks for each series, reservation counts for upcoming ones, and likes and comments on the first five episodes. Reading those through one API gets them back as JSON, ready for a sheet or an AI assistant, from any country and without the app.

## What to call

| Step | Endpoint | Price |
|---|---|---|
| Hottest or newest series by genre, for live-action, AI-made or animated dramas, 24 a page | [series by genre](/apis/hongguo/categories/series/list/) | $0.016 |
| The 100 upcoming series with the most reservations, with expected release dates | [release calendar](/apis/hongguo/releases/list/) | $0.016 |
| Reviews of one series, 20 a page | [series reviews](/apis/hongguo/series/reviews/list/) | $0.016 |
| Likes and comments of one of episodes 1 to 5 | [episode likes and comments](/apis/hongguo/episodes/metrics/) | $0.0035 |
| Comments on one of episodes 1 to 5, 20 a page | [episode comments](/apis/hongguo/episodes/comments/list/) | $0.016 |
| What Hongguo recommends next to a series | [related series](/apis/hongguo/series/related/list/) | $0.016 |

Each series on a list comes with its ID and link, title, synopsis, genre tags, rating out of 10, credited cast, episode count, whether it has finished, its heat figure and its filing number. The lists can also be narrowed to series released in the last 7, 14, 30 or 90 days, or to those aimed at male or female viewers.

## What a real run looks like

On 21 December 2026, between 11:40 and 11:45 Beijing time, we read the hottest live-action, AI-made and animated lists, the hottest live-action series released in the last 7 and the last 30 days, and the release calendar. Then we took the live-action No. 1 apart: its first five episodes, the first page of its reviews and the first page of comments on episode 1. Fourteen calls cost $0.149.

| List | No. 1 | Heat | Episodes | Rating |
|---|---|---|---|---|
| Live-action | 闪婚老公动了心, an urban romance: a surgeon marries a stranger to put her sick grandfather's mind at rest | 64.88 million | 84 | 9.4 |
| AI-made | 持械入宋：第十二季, season 12 of a costume drama | 99.74 million | 142 | 9.3 |
| Animated | 万妖图录传第十六季, season 16 of a fantasy series | 106.69 million | 210 | 9.6 |

What a team choosing titles would take from it:

- **The hot list is last month's releases.** 23 of the 24 hottest live-action series came out in the last 30 days, and 8 of them in the last 7. The one older title, at No. 18, was 蜜梨传3, a third season. Read the list as "what is new and working", not "what has lasted".
- **Heat bunches up; likes do not.** Heat on that page ran from 49.12 million at No. 24 to 64.88 million at No. 1, within a factor of 1.32. Likes were 120 times apart at almost the same heat: about 3.95 million for 与君朝朝赴明月 at No. 3, about 33,000 for 黄金瞳之鉴宝风云 at No. 22.
- **Romance leads live-action.** 10 of the 24 carry the romance tag, and 7 carry 先婚后爱, "married first, in love later". 17 are set in the present day and 5 in imperial times.
- **AI-made and animated dramas run longer, and more of them are sequels.** Their No. 1s had 1.54 and 1.64 times the heat of the live-action No. 1, and none of the 48 credits a cast. Live-action series ran 64 to 95 episodes (median 77). The AI-made median was 137 and the animated median 200, with four animated series at 999 or 1,000 episodes. One live-action title of 24 was a second season or later, against 6 of 24 AI-made and 13 of 24 animated titles.
- **The calendar is almost all sequels.** All 100 upcoming titles could only be reserved. 90 were a later season or a numbered sequel, among them season 13 of the AI-made No. 1 (3.24 million reservations, expected 15 January) and season 17 of the animated No. 1 (3.36 million, 16 January). The most reserved was 女相师2, with 10.80 million, expected 23 January 2027. Only 40 of the 100 gave a date. The rest said "coming soon", "within three days", "within a week" or only a month.

## One hit up close

The live-action No. 1 had been out for about eleven days: the earliest comment on its first episode was posted at 00:06 on 10 December, Beijing time. Its sequel, 闪婚老公动了心2, was already on the release calendar with 2.92 million reservations, expected in February.

| Episode | Likes | Comments |
|---|---|---|
| 1 | 143,392 | 1,863 |
| 2 | 59,614 | 914 |
| 3 | 78,358 | 803 |
| 4 | 45,081 | 1,229 |
| 5 | 34,824 | 759 |

- **Likes fell, but not in a straight line.** By episode 5 likes were 24% of episode 1. Episode 3 drew 31% more likes than episode 2, and episode 4 drew 53% more comments than episode 3. With no views per episode on Hongguo's web pages, likes and comments are what there is to compare.
- **The AI-made hit has a louder audience.** Episode 1 of 持械入宋：第十二季 had 98,079 likes and 17,335 comments: 68% of the live-action hit's likes, and 9.3 times its comments.
- **Reviews talk about the actors.** 15 of the first 20 reviews gave five stars. 16 named one of the two leads, and four asked for a second season. One review and one comment said they had seen the story before, as an AI-made drama and as an animated one.

## Things to know before you build a sheet

- Heat, likes and bookmarks are Hongguo's own figures. Likes and bookmarks are rounded (2.16 million comes back as 2160000) and marked as estimated.
- The hottest-first lists were in strict heat order, except the last-7-days list, which was out of order in six places. Sort by heat yourself if that is what you need.
- New titles often have no rating yet: 5 of the 24 live-action titles had none.
- Episode data covers episodes 1 to 5, the ones Hongguo publishes on the web.
- The release calendar comes as one page of 100. Series IDs from the lists work in the episode, review and comment calls.

## A weekly short-drama sheet

1. Every Monday, read the hottest live-action, AI-made and animated lists and the live-action list for the last 7 days.
2. Keep series ID, title, heat, rating, episode count and genre tags, and store every run: the hot list turns over as new series come out.
3. Read the release calendar and flag sequels of series you follow, and titles above your reservation threshold.
4. For the five newest entries, read episodes 1 to 5 and the first page of reviews, and hand the text to your AI assistant to translate and sum up what viewers liked and disliked.

Four list pages, the calendar, five review pages and 25 episode reads a week come to $0.99 a month. For Douyin, RedNote, Weibo and Bilibili, see [whether there is an English API for Chinese social media data](/answers/chinese-social-media-api-english/). The calls also work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can ask: "Which new live-action dramas entered Hongguo's hot list this week, and what do the first reviews say?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Hongguo series by genre](https://okdata.online/apis/hongguo/categories/series/list/) `hongguo.categories.series.list`: $0.016 per call · about 24 results per page
- [Hongguo release calendar](https://okdata.online/apis/hongguo/releases/list/) `hongguo.releases.list`: $0.016 per call · about 100 results per page
- [Hongguo series reviews](https://okdata.online/apis/hongguo/series/reviews/list/) `hongguo.series.reviews.list`: $0.016 per call · about 20 reviews per page
- [Hongguo episode likes and comments](https://okdata.online/apis/hongguo/episodes/metrics/) `hongguo.episodes.metrics`: $0.0035 per call
- [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/) `hongguo.episodes.comments.list`: $0.016 per call · about 20 comments per page
- [Hongguo related series](https://okdata.online/apis/hongguo/series/related/list/) `hongguo.series.related.list`: $0.016 per call · about 16 results per page

## More about Hongguo (Hongguo Short Drama)

- [Hongguo (Hongguo Short Drama) API](https://okdata.online/apis/hongguo/)

## Sources

Where people asked this (read 2026-12-21): 

- https://hongguoduanju.com/detail?series_id=7716027118269778969
- https://okdata.online/apis/hongguo/categories/series/list/

Updated 2026-12-21
