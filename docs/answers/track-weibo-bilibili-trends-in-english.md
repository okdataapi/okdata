Canonical page: https://okdata.online/answers/track-weibo-bilibili-trends-in-english/

# How can I track Weibo and Bilibili trends in English?

> Pull the Weibo hot search and Bilibili trending boards as JSON from any country and let an AI model turn them into an English digest: what each board covers, a real run, the cost.

**Short answer: **Read both boards through okdata and translate the topic names with an AI model. Weibo hot search ($0.0025 a call) and Bilibili's trending board ($0.0025 a call) each come back as about 50 rows with rank, topic and heat, with no Chinese account or phone number, to callers in any country. One snapshot of both costs $0.005, and the topic names are short enough for any LLM to turn into an English digest.

Weibo and Bilibili are where China's news cycle and its youth culture surface first, but both boards are in Chinese, both sit behind apps that want a Chinese phone number, and neither offers an English view. Agencies, analysts and brand teams outside China usually end up asking a colleague in Shanghai for screenshots.

You don't need the apps. Each board is one API call that returns the topics in order, with the heat number the platform prints next to them. Feed the rows to an LLM and you have an English trend brief in seconds.

## What each board tells you

| Board | What it shows | Endpoint | Price |
|---|---|---|---|
| Weibo hot search | Social news, celebrities, policy, viral incidents; promoted rows already removed | [hot search](/apis/weibo/trends/list/) | $0.0025 |
| Bilibili trending searches | What under-30s search for: games, tech, anime, sport | [trending searches](/apis/bilibili/trends/list/) | $0.0025 |
| Bilibili popular videos | The videos behind the trends, with views, likes and comments | [popular videos](/apis/bilibili/videos/trending/) | $0.0025 |

When a topic needs context, search the posts behind it with [Weibo post search](/apis/weibo/posts/search/) ($0.0025).

## What a real run looks like

We pulled both boards at 11:36 Beijing time on 27 November 2026. Each returned 50 rows.

| Rank | Weibo hot search | Bilibili trending |
|---|---|---|
| 1 | Hotel turns away a woman for being over 40 | WBG announces Elk is leaving the team |
| 2 | Police respond after 50+ people pick an orchard's tangerines and leave 10 yuan | What the final Avengers 5 trailer reveals |
| 3 | China's 15th five-year plan for trade in services | Nvidia and Kioxia push memory to a million GB |
| 4 | — | DeepSeek launches a price calculator |
| 5 | Actor Lai Kuan-lin's period-drama scene | OpenAI publishes a major physics paper |

Three things are worth knowing before you build a digest:

- **The boards barely overlap.** None of Bilibili's top ten was on Weibo's list. Weibo leaned to social news and policy; Bilibili to AI, chips, games and sport. Track one and you miss half the story.
- **The same story can wear different headlines.** League of Legends roster news was on both: Weibo carried three rows about the pro player Viper saying goodbye (ranks 7, 10 and 28), while Bilibili's number one was WBG announcing Elk's departure. Matching by keyword alone would not link them; ask the LLM to group related topics.
- **Heat is not comparable across platforms.** Bilibili's top topic scored 14.7 million, Weibo's 1.17 million. Compare a topic with itself over time, not one board with the other. Weibo's ranks also skip numbers (4 and 8 here) where promoted slots were removed.

## An hourly English digest

1. Call both boards once an hour and store each snapshot with its time.
2. Flag topics that are new since the last snapshot or climbed more than ten places.
3. Send the flagged rows to an LLM: translate the names, group related topics and add a line of context.
4. Post the result to Slack or email.

Hourly snapshots of both boards for a month come to $3.60. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can just ask: "What's trending on Weibo and Bilibili right now? Translate and group it."

For Bilibili beyond the trending board (search, comments, creator profiles and rate cards), see [Bilibili data in English for teams outside China](/answers/bilibili-data-outside-china-english/).

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page
- [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/) `bilibili.videos.trending`: $0.0025 per call · about 20 videos per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there an API for Bilibili's popular (热门) board?](https://okdata.online/answers/bilibili-popular-board-api/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Trending posts API](https://okdata.online/roles/posts-trending/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-27): 

- https://okdata.online/apis/weibo/trends/list/

Updated 2026-12-12
