Canonical page: https://okdata.online/answers/xigua-creator-videos-export/

# How do I get play counts for all of a Xigua Video creator's videos?

> From a Xigua Video user ID or profile link, page through a creator's videos newest first with title, plays, likes, comments, shares and length. A real run from 29 November 2026.

**Short answer: **Pass a Xigua Video creator's user ID or ixigua.com/home/ link to okdata's Xigua Video creator videos and you get about 30 videos a page, newest first, with title, plays, likes, comments, shares, saves and length, for $0.0025 a page and no login. Ten pages, around 300 videos, cost $0.025.

Xigua Video (西瓜视频) is ByteDance's longer-form video app in China, closer to YouTube than to Douyin, and it shares accounts with Toutiao, the company's news app. Many Chinese media outlets and explainer channels post to both. If you are judging how a creator or outlet actually performs on video, you need per-video play counts, and Xigua's profile pages don't let you sort or export them.

## The user ID

A profile link looks like `ixigua.com/home/51050126444/`; the digits after `/home/` are the user ID, the same one the account uses on Toutiao. You can also pass the link itself as `url`.

## What comes back

Call [Xigua Video creator videos](/apis/xigua/users/videos/list/) with `id` or `url`. Videos come newest first, about 30 a page:

- `title`, `published_at`
- `metrics.views`, `likes`, `comments`, `shares`, `favorites`
- `url`: the video link

Pass `page.next_cursor` for the next page. Xigua doesn't publish repost counts, so `metrics.reposts` is always empty.

## A real run

On 29 November 2026 we pulled the first page for 闪电新闻, the news app of Shandong's provincial broadcaster (user ID 51050126444): 30 videos posted from 20 to 27 November, for $0.002. The best video had 1,121 plays and the weakest 47; most sat between 100 and 500. The same account has about 5.6 million followers on Toutiao, so its audience clearly isn't watching on Xigua. That is the kind of gap a follower count alone hides.

## Related endpoints

| Need | Endpoint | Price |
|---|---|---|
| Video list | [Xigua Video creator videos](/apis/xigua/users/videos/list/) | $0.0025 a page |
| Profile: followers, likes, video count | [Xigua Video creator profile](/apis/xigua/users/get/) | $0.0025 |
| One video in detail | [Xigua Video video](/apis/xigua/videos/get/) | $0.005 |

Loop over the cursor and write title, date, plays and likes to a CSV; titles are Chinese, and an LLM can translate and tag them in one pass. For Toutiao follower counts, see [checking a Toutiao account's followers](/answers/toutiao-account-followers/). New accounts get free credit.

## Endpoints used

- [Xigua Video creator videos](https://okdata.online/apis/xigua/users/videos/list/) `xigua.users.videos.list`: $0.0025 per call · about 30 videos per page
- [Xigua Video creator profile](https://okdata.online/apis/xigua/users/get/) `xigua.users.get`: $0.0025 per call
- [Xigua Video detail](https://okdata.online/apis/xigua/videos/get/) `xigua.videos.get`: $0.005 per call

## More about Xigua Video

- [Xigua Video API](https://okdata.online/apis/xigua/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/xigua/users/videos/list/

Updated 2026-11-29
