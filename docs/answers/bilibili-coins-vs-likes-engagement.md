Canonical page: https://okdata.online/answers/bilibili-coins-vs-likes-engagement/

# How can I tell whether a Bilibili creator's audience is really engaged, beyond views and likes?

> On Bilibili, coins cost the viewer something and likes do not. Compare coins per view across creators with a Bilibili creator and video API, no Chinese account needed. Real run and cost.

**Short answer: **Look at coins per view. A coin costs the viewer one of a few coins they earn each day, so people give them only to creators they back, while a like is free. Read each creator's newest videos through okdata: one profile, one upload list and five videos per creator is $0.0175, from any country and with no Bilibili account. In our run two videos with over a million views each had coin rates of 2.2% and 0.044%, a 50-fold gap that views and likes alone did not show.

A games publisher outside China is choosing Bilibili creators for a launch. The agency's deck lists followers, views and likes, and every creator on it looks big. What the deck does not say is whether viewers care about the creator or just scrolled past.

Bilibili has a signal most platforms lack: coins (投币). Each viewer gets a small daily allowance of coins and can give one or two to a video. Giving a coin costs them something; a like costs nothing. So the share of viewers who give a coin says far more about loyalty than views or likes do. Favorites (收藏) are a second useful signal: people save what they want to come back to.

## What to read

| What | Endpoint | Price |
|---|---|---|
| Creator profile: followers, video count, total likes | [creator profile](/apis/bilibili/users/get/) | $0.0025 |
| A creator's newest uploads | [creator videos](/apis/bilibili/users/videos/list/) | $0.0025 |
| One video: views, likes, coins, favorites, shares, comments, danmaku | [video detail](/apis/bilibili/videos/get/) | $0.0025 |

The creator ID is the number after `space.bilibili.com/` in a creator's link. Everything comes back as JSON, so a script or an AI assistant can build the table.

## What a real run looks like

On 29 November 2026 we ran the open-source [bilibili-creator-monitor](https://github.com/okdataapi/bilibili-creator-monitor) script on four large creators, five newest videos each: 28 calls, $0.056. Two of the videos were posted on 28 November:

| Video (posted 28 Nov) | Views | Likes | Coins | Coins per view |
|---|---|---|---|---|
| 影视飓风 (MediaStorm), behind-the-scenes video | 2,069,070 | 128,005 | 45,873 | 2.2% |
| 央视新闻 (CCTV News), "Learn Chinese, go to the Northeast" | 1,030,918 | 76,498 | 455 | 0.044% |

Both passed a million views and both had tens of thousands of likes. The coin rates differ 50 times. MediaStorm's 25 November video did the same thing at a larger scale: 4,461,362 views and 75,482 coins, 1.7%. A news account reaches many people who like a clip and move on; a creator with a loyal audience gets paid in coins.

Follower counts tell a story of their own. Over the six days since our previous run, the creator with the most followers of the four, 罗翔说刑法 (32.18 million), lost 2,353, while MediaStorm gained 41,913. Size and momentum are different things.

## A weekly engagement sheet

1. List the creators you are weighing by their IDs.
2. Each week read the profile, the upload list and the five newest videos for each.
3. Keep views, likes, coins and favorites per video, and work out coins per view and favorites per view.
4. Compare creators on the median of their recent videos, not on one hit, and watch the follower change between weeks.

Ten creators every week comes to $0.70 a month. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also ask: "Of these ten Bilibili creators, whose last five videos have the highest coins per view?"

Numbers are as of the moment of each read. Rates on a video posted yesterday are still moving, so compare videos of similar age.

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) `bilibili.users.get`: $0.0025 per call
- [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`: $0.0025 per call · about 30 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) `bilibili.videos.get`: $0.0025 per call

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [How do I find Bilibili creators (UP主) in a niche for sponsorships?](https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [How do I scrape the comments on a Bilibili video?](https://okdata.online/answers/bilibili-video-comments-api/)
- [Can ChatGPT or Claude summarize a Bilibili video? (2026)](https://okdata.online/answers/can-ai-summarize-bilibili-video/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-11-29): 

- https://github.com/okdataapi/bilibili-creator-monitor

Updated 2026-11-29
