Canonical page: https://okdata.online/answers/kuaishou-creator-videos-export/

# How do I export all of a Kuaishou creator's videos with play counts?

> Give a Kuaishou user ID and page through a creator's videos, latest or most popular first, with caption, plays, likes, comments, shares and date. A real run and the cost per page.

**Short answer: **Pass a Kuaishou creator's user ID to okdata's Kuaishou account videos and you get about 20 videos a page with caption, plays, likes, comments, shares, saves and post time, for $0.022 a page and no Kuaishou login. 200 videos is 10 pages, $0.22. Followers and total likes come from the account profile at $0.022.

Kuaishou (快手) is China's second short-video app after Douyin, strong in smaller cities and big in live commerce. Brands and agencies vetting a Kuaishou creator want the recent post history with plays per video, to see whether one viral hit is hiding a flat channel. The app shows videos one at a time, hides play counts on many of them, and has no export, and Kuaishou's own open platform only covers accounts that authorise your app.

## Getting the user ID

The endpoint takes the numeric user ID, not the Kuaishou handle. Either search by name with [Kuaishou user search](/apis/kuaishou/users/search/) and read `id`, or take `author.id` from any of the creator's videos.

## Pulling the videos

Call [Kuaishou account videos](/apis/kuaishou/users/videos/list/) with `id`. `sort` is `latest` (default) or `popular`. Each video has:

- `text`: caption and hashtags (Kuaishou videos have no separate title, so `title` is empty)
- `published_at`: post time in UTC
- `metrics.views`, `likes`, `comments`, `shares`, `favorites`
- `url`: the video link

For the next page pass `page.next_cursor` back; cursors last 24 hours.

## A real run

On 29 November 2026 we pulled the latest page for People's Daily's Kuaishou account (user ID 1096637401): 20 videos posted between 5 and 27 November, for $0.02. The most-played had 5,230,692 plays; the least had 145,745, a gap of more than 30 times on the same account in the same month. The most-liked video had 223,096 likes and the most-commented 3,042 comments. Spreads like this are normal, which is why a median and a floor tell you more about a creator than an average.

## Into a spreadsheet

| Need | Endpoint | Price |
|---|---|---|
| Video list | [Kuaishou account videos](/apis/kuaishou/users/videos/list/) | $0.022 a page |
| Followers, following, total likes | [Kuaishou account profile](/apis/kuaishou/users/get/) | $0.022 |

Loop over the cursor, write date, caption, plays, likes and comments to a CSV, and sort it. Comparing 10 creators on their last 3 pages each, plus their profiles, costs $0.88. Captions are in Chinese; an LLM pass translates them and tags the topics. Through MCP you can also ask Claude directly which video did best this month. New accounts get free credit.

## Endpoints used

- [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/) `kuaishou.users.videos.list`: $0.022 per call · about 20 videos per page
- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/) `kuaishou.users.get`: $0.022 per call
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/) `kuaishou.users.search`: $0.022 per call · about 20 accounts per page

## More about Kuaishou

- [Kuaishou API](https://okdata.online/apis/kuaishou/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [How can a team outside China get Kuaishou creator and video data?](https://okdata.online/answers/kuaishou-data-outside-china-english/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [How do I get Kuaishou's hot list through an API?](https://okdata.online/answers/kuaishou-hot-list-api/)
- [How do I search Kuaishou videos by keyword and export their comments?](https://okdata.online/answers/kuaishou-search-export-comments/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Account search API](https://okdata.online/roles/accounts-search/)
- [Kuaishou hot list: today’s list](https://okdata.online/tools/hot-search/kuaishou/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/kuaishou/users/videos/list/

Updated 2026-11-29
