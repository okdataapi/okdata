Canonical page: https://okdata.online/answers/douyin-live-room-data/

# How do I get Douyin live room data: viewers, likes and top streamers?

> A Douyin live room's current viewers and likes by room or account, rooms live now for a keyword with total visitors, and Xingtu's live-selling boards by category. What comes back, and the cost.

**Short answer: **With a room number, okdata's Douyin live room returns whether it is live, people watching now and likes, for $0.0025; some answers also carry people since it started and the number of products in the shopping bag. With only the account, Douyin account live status costs $0.005 and gives the room number, viewers now and the host's followers. For total visitors you can count on, Douyin live search lists rooms live now for a keyword, 10 a page, for $0.075. For top live sellers, Douyin live streamer boards return 100 streamers per board for $0.007. The list of products in a room is not available from these calls.

Live selling is a large share of e-commerce in China, and much of it happens on Douyin, China's TikTok. Live room data comes in two kinds, with separate endpoints. One is the state of a room right now: live or not, how many people are watching, likes, and in some answers how many have come in and how many products hang in its shopping bag (小黄车, the "little yellow cart"). That suits watching a competitor's streams. The other is the boards: who sold best in a category yesterday, last week or last month, which suits finding streamers and reading a market. Room data is a snapshot of the moment you ask; for a viewer curve over a stream you poll on a schedule.

## The calls

1. **A room.** [Douyin live room](/apis/douyin/live/rooms/get/) takes the room number or a `live.douyin.com/…` link; the number is the digits in that link and stays the same from one stream to the next. It returns `status` (`live` or `offline`), title, host, start time, and under `metrics`: `viewers` (watching now) and `likes`. `total_viewers` (since the stream started) and `products` (items in the shopping bag) are in some answers only; when they are missing, `meta.unavailable` lists them.
2. **By account.** With only the streamer's profile link or sec_uid (the account ID starting `MS4wLjAB`), use [Douyin account live status](/apis/douyin/live/users/get/). When live it returns the room number, title, start time, people watching now and the host's followers, usually likes as well; people since the start are mostly missing.
3. **Rooms live now, by keyword.** [Douyin live search](/apis/douyin/live/rooms/search/) lists rooms that are live right now for a keyword, 10 a page, $0.075 a page. Each comes with viewers now, total visitors, likes, start time and the host's followers, and `ext` shows whether the shopping cart is on. It gives no room number (`id` is null); to keep watching one room, pass its `host.id` to account live status.
4. **Boards.** [Douyin live streamer boards](/apis/douyin/live/streamers/trending/) are the boards Xingtu (巨量星图, Douyin's creator marketplace) publishes. `board` defaults to `sales` (live selling); `category` picks one of 10 product categories such as apparel, beauty or snacks; `period` is `day`, `week` or `month`. Each answer holds 100 streamers with rank, name, followers, category, a sales band in `gmv`, the number of products sold and the Xingtu creator ID.
5. **A streamer's recent record, if needed.** [Douyin streamer live figures](/apis/douyin/live/streamers/metrics/) takes the Xingtu creator ID from a board and returns the last 30 or 90 days: the number of sessions and, per session on average, views, people who watched, people watching at once (average and peak), seconds a viewer stayed and engagement; for live sellers also bands for sales, GPM and average price, and the number of products. $0.06 a call.

## A real run

Early on November 20, 2026 (Beijing time) we pulled the daily live-selling board for snacks. It listed 100 streamers, and the top six all sat in the same sales band, 200,000 to 2,000,000 yuan. Number two:

```json
{
  "rank": 2,
  "name": "(name withheld)",
  "followers": 16526588,
  "category": "休闲食品",
  "gmv": { "min": 200000, "max": 2000000 },
  "products": 6,
  "id": "6819657623923589127"
}
```

`room_id` was empty for all 100, marked `platform` in `meta.unavailable`, so a board does not lead straight to a room. At the same time we looked up the room of 东方甄选 (East Buy, one of Douyin's best-known live sellers), number 80017709309. At 2:30 a.m. it was not live:

```json
{ "id": "80017709309", "status": "offline", "title": "美好生活，尽在东方甄选~", "host": { "name": "东方甄选" },
  "metrics": { "viewers": null, "total_viewers": null, "likes": null, "products": null } }
```

An offline room returns its title and host, with every count null. The numbers come only while a stream is on.

On December 22, 2026 we passed the Xingtu ID of that day's number one on the default board (live selling, apparel) to streamer figures for 30 days: 9 sessions; per session on average 4,773,461 views by 1,200,583 people, 17,305 watching at once and 35,647 at the peak, 399 seconds per viewer; 1,064 products. Average sales per session came back as a band with no upper end, `{ "min": 100000000, "max": null }`.

## What it costs

| Approach | Calls | Cost |
|---|---|---|
| One room, once | 1 | $0.0025 |
| 20 rooms every 10 minutes through a 4-hour stream | 480 | $1.20 |
| Rooms live now for one keyword, 3 pages (30 rooms) | 3 | $0.225 |
| Daily boards for 10 categories | 10 | $0.07 |
| One board, then 30-day figures for the top 10 | 11 | $0.607 |

The room call already tells you whether a stream is on. Check every half hour and only poll often once the room is live; that costs far less than polling all day. There is no point polling more often than every 5 minutes: a reading can stay the same for about that long.

## Gotchas

- **No product list.** Which products are in the shopping bag, their prices and sales are not returned, and the count in `products` is only in some answers.
- **Snapshots, no history.** A stream's viewer curve or peak has to be built by polling and storing it yourself.
- **Readings can hold for minutes.** A room's figures can stay the same for up to about 5 minutes, so two calls closer together may return the same numbers.
- **Sales are bands.** `gmv` on the boards, and `avg_gmv` and `gpm` in streamer figures, are ranges from Xingtu, not exact amounts; the top band has no upper end (`max` is null).
- **Boards lag a little.** Boards come from a shared snapshot up to 5 minutes old, and the daily board is the previous day's by default.
- **Board IDs are Xingtu IDs.** The Xingtu creator ID is not the Douyin account ID; to watch a listed streamer's room you need their profile or room link from elsewhere.
- **Nothing about viewers.** Viewer lists, gifts, live comments and fan clubs are not returned.

## Related

- The products and reviews behind live selling: [How do I get Douyin Shop product and review data?](/answers/douyin-shop-products-reviews/)
- Creator prices on Xingtu: [How do I check Douyin Xingtu creator rates in bulk?](/answers/xingtu-creator-rates-bulk/)
- Daily competitor tracking: [How do I track a competitor's Douyin account every day?](/answers/douyin-competitor-account-tracking/)
- Finding creators: [creator discovery](/solutions/creator-discovery/)

## Endpoints used

- [Douyin live room](https://okdata.online/apis/douyin/live/rooms/get/) `douyin.live.rooms.get`: $0.0025 per call
- [Douyin account live status](https://okdata.online/apis/douyin/live/users/get/) `douyin.live.users.get`: $0.005 per call
- [Douyin live search](https://okdata.online/apis/douyin/live/rooms/search/) `douyin.live.rooms.search`: $0.075 per call · about 10 results per page
- [Douyin live streamer boards](https://okdata.online/apis/douyin/live/streamers/trending/) `douyin.live.streamers.trending`: $0.007 per call · about 100 results per page
- [Douyin streamer live figures](https://okdata.online/apis/douyin/live/streamers/metrics/) `douyin.live.streamers.metrics`: $0.06 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-20): 

- https://ask.csdn.net/questions/8113525
- https://www.zhihu.com/question/525769591

Updated 2026-12-28
