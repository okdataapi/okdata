Canonical page: https://okdata.online/answers/toutiao-account-followers/

# How do I check a Toutiao account's follower count, in bulk?

> Give a Toutiao user ID or profile link and get name, bio, verification, followers and total likes, with followers split into Toutiao and Xigua Video. Cost per account and a daily follower log.

**Short answer: **Pass a Toutiao user ID or profile link to okdata's Toutiao account profile and you get name, bio, verification, followers and total likes for $0.0025 a call, no Toutiao login. The full view splits followers into Toutiao and Xigua Video and adds the video count and the province the account posts from. A hundred accounts cost $0.25; run it daily for a follower log.

Toutiao (今日头条) is ByteDance's news and article app in China, and many media brands and creators run accounts there. Picking partners, tracking competitors or reporting on accounts all start with follower counts. The app shows them one profile at a time and keeps no history.

## Finding the user ID

A profile link looks like `toutiao.com/c/user/51050126444/`: the digits after `/user/` are the user ID. The `toutiao.com/c/user/token/…` links the app shares work too; the first lookup is a little slower and the ID is remembered after that. An article's author.id is the same ID.

## What comes back

| Data | Endpoint | Price |
|---|---|---|
| Account: name, bio, verification, followers, total likes | [Toutiao account profile](/apis/toutiao/users/get/) | $0.0025 |
| One article: text, reads, comments | [Toutiao article](/apis/toutiao/articles/get/) | $0.0025 |

Followers are the number the profile shows. With `view: "full"`, ext adds Toutiao and Xigua Video followers separately, the video count and the posting province.

## A real run

On 29 November 2026 we looked up 闪电新闻, the news app of Shandong's provincial broadcaster (user ID 51050126444): 5,593,006 followers and 91,074,885 total likes, for $0.002.

## Bulk and daily

Put the account IDs in a list, call once per account and append each result to a CSV with the date. Run it daily and within a week you can see who is growing. Through MCP it also works in Claude or Dify: ask "which of these 20 Toutiao accounts has the most followers?". New accounts get free credit.

## Endpoints used

- [Toutiao account profile](https://okdata.online/apis/toutiao/users/get/) `toutiao.users.get`: $0.0025 per call
- [Toutiao article](https://okdata.online/apis/toutiao/articles/get/) `toutiao.articles.get`: $0.0025 per call
- [Toutiao hot board](https://okdata.online/apis/toutiao/trends/list/) `toutiao.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Toutiao

- [Toutiao API](https://okdata.online/apis/toutiao/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Toutiao hot board: today’s list](https://okdata.online/tools/hot-search/toutiao/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/toutiao/users/get/

Updated 2026-11-29
