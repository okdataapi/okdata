Canonical page: https://okdata.online/answers/kuaishou-data-outside-china-english/

# How can a team outside China get Kuaishou creator and video data?

> Read Kuaishou creators, their newest videos and each video's views, likes, comments and saves from any country, with no Kuaishou account or Chinese phone number, as JSON for a sheet or AI agent.

**Short answer: **Call Kuaishou through okdata instead of the app: it returns public creator profiles and videos to callers in any country, with no Kuaishou account, Chinese phone number or cookies. Watching four creators and their 20 newest videos costs $0.176 a run, and every video comes back with views, likes, comments, saves and shares.

Kuaishou is China's second short-video app, strongest outside the big cities, and food, farming and livestream-selling creators do well there. A brand or agency abroad that sells into China, or studies it, usually hits the same walls: the app wants a Chinese phone number, the web version shows little without logging in, and nothing is in English.

Reading Kuaishou through one API avoids all of that. You send a creator ID or a keyword and get JSON back: followers, video count and total likes for the creator, and views, likes, comments, saves and shares for each video. A script, a spreadsheet or an AI assistant takes it from there.

## What you can read

| You want | Endpoint | Price |
|---|---|---|
| A creator's followers, video count and total likes | [creator profile](/apis/kuaishou/users/get/) | $0.022 |
| A creator's newest videos with their numbers | [creator videos](/apis/kuaishou/users/videos/list/) | $0.022 |
| Videos about a keyword, brand or product | [video search](/apis/kuaishou/videos/search/) | $0.022 |
| Creators in a niche | [creator search](/apis/kuaishou/users/search/) | $0.022 |
| What viewers say under a video | [video comments](/apis/kuaishou/videos/comments/list/) | $0.0025 |

## What a real run looks like

We ran the open-source [kuaishou-creator-monitor](https://github.com/okdataapi/kuaishou-creator-monitor) script on 1 December 2026 for four food creators, and compared it with a run six days earlier. Eight calls cost $0.16.

| Video | Views | Likes | Saves |
|---|---|---|---|
| "#杂粮玉米大饼" (multigrain corn pancake), 25 Nov | 91,258 | 781 | 899 |
| Same video, 1 Dec | 340,858 | 3,298 | 3,136 |
| Another creator's home-renovation vlog, 1 Dec | 280,173 | 2,993 | 598 |

The recipe video grew to 3.7 times its views in six days, and its saves reached 95% of its likes. The vlog, with a similar number of likes, was saved a fifth as often. Across the 80 videos in the run, the ones that teach a dish led on saves per like; one even had more saves than likes.

For a brand this is a useful split. Views and likes tell you what people watched. Saves tell you what they plan to come back to and use, which is closer to buying intent for anything from cookware to flour.

## A weekly sheet for a team abroad

1. Pick the creators in your category, or find them with creator search.
2. Each week, read their profile and newest videos and store one row per video.
3. Sort by saves per like and by view growth since last week.
4. Hand the top rows to your AI assistant to translate titles and draft the note.

Ten creators every week comes to $1.76 a month. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also ask: "Which of these Kuaishou cooking creators gained the most saves this week?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/) `kuaishou.users.get`: $0.022 per call
- [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/) `kuaishou.users.videos.list`: $0.022 per call · about 20 videos per page
- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) `kuaishou.videos.search`: $0.022 per call · about 10 videos per page
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/) `kuaishou.users.search`: $0.022 per call · about 20 accounts per page
- [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/) `kuaishou.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Kuaishou

- [Kuaishou API](https://okdata.online/apis/kuaishou/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [How do I export all of a Kuaishou creator's videos with play counts?](https://okdata.online/answers/kuaishou-creator-videos-export/)
- [How do I search Kuaishou videos by keyword and export their comments?](https://okdata.online/answers/kuaishou-search-export-comments/)
- [What is a Kuaishou video ID, and how do I use a v.kuaishou.com link?](https://okdata.online/answers/kuaishou-video-id-short-link/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How do I get Kuaishou's hot list through an API?](https://okdata.online/answers/kuaishou-hot-list-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Account search API](https://okdata.online/roles/accounts-search/)
- [Kuaishou hot list: today’s list](https://okdata.online/tools/hot-search/kuaishou/)

## Sources

Where people asked this (read 2026-11-29): 

- https://github.com/okdataapi/kuaishou-creator-monitor

Updated 2026-12-01
