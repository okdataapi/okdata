Canonical page: https://okdata.online/answers/youtube-views-per-subscriber-sponsorship/

# How do I check whether a YouTube channel's subscribers still watch its new videos before sponsoring it?

> Subscriber count is a lifetime number. Divide the median views of a channel's newest videos by its subscribers to see who watches now. Real numbers from six tech channels, plus the cost.

**Short answer: **Pull the channel's subscriber count and its 12 newest videos, take the median views, and divide by subscribers. In our December 2026 run across six big tech channels the result ran from 4.7 to 50.1 views per 100 subscribers: a 25.7M-subscriber channel had the same median as one with 3.68M. With okdata one channel costs $0.0675, with no Google Cloud project or quota.

A sponsorship rate card usually starts from subscribers. But a subscriber count adds up everyone who ever clicked Subscribe, minus closed and spam accounts, and YouTube only shows a shortened figure publicly. It says nothing about how many of those people still watch. The quickest check is to compare what the channel's recent videos actually get with that headline number.

## The check

1. Get the channel's subscribers with [YouTube channel profile](/apis/youtube/channels/get/).
2. List its newest videos with [channel videos](/apis/youtube/channels/videos/list/) and read each one's views, likes and publish date with [YouTube video details](/apis/youtube/videos/get/).
3. Take the **median** views of the newest 12 (one viral hit won't skew it) and divide by subscribers.

## What it looks like on real channels

We ran this on December 8, 2026 with the open-source [youtube-channel-monitor](https://github.com/okdataapi/youtube-channel-monitor) script:

| Channel | Subscribers | Median views, 12 newest | Views per 100 subs | Likes per 1,000 views |
|---|---|---|---|---|
| Unbox Therapy | 25.7M | 1.20M | 4.7 | 3.1 |
| Linus Tech Tips | 16.9M | 1.08M | 6.4 | 15.5 |
| Dave2D | 3.68M | 1.19M | 32.4 | 14.1 |
| MKBHD | 21.5M | 7.87M | 36.6 | 15.0 |
| Mrwhosetheboss | 23.2M | 11.3M | 48.8 | 11.1 |
| JerryRigEverything | 10.4M | 5.21M | 50.1 | 15.4 |

The channel with the most subscribers had the same median as one with a seventh of them. Its like rate was also the outlier: 3.1 per 1,000 views against 11 to 15.5 for the rest.

## The date trap

"The 12 newest videos" covers different periods on different channels. Linus Tech Tips posted its 12 between Nov 30 and Dec 7, so most were days old and still climbing; Dave2D's went back to June and had months to collect views. Before comparing two channels, check the `published_at` range, or compare videos at the same age. Running the check daily and appending to a CSV lets you read every video's views at day 7.

## Cost

| What | Calls | Cost |
|---|---|---|
| One channel, 12 newest videos | 14 | $0.0675 |
| A shortlist of 20 channels | 280 | $1.35 |

## Example

```bash
curl -s -G "https://api.okdata.online/v1/youtube/list/channel_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=@JerryRigEverything"
```

## Endpoints used

- [YouTube channel profile](https://okdata.online/apis/youtube/channels/get/) `youtube.channels.get`: $0.005 per call
- [YouTube channel videos](https://okdata.online/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`: $0.0025 per call · about 30 videos per page
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [Is there a YouTube search API without the 100-searches-a-day limit, and can it search inside one channel?](https://okdata.online/answers/youtube-video-search-api/)
- [How do I get a YouTube channel's subscriber count and stats through an API?](https://okdata.online/answers/youtube-channel-subscriber-count-api/)
- [How do I track clip views on TikTok, YouTube Shorts, Instagram Reels and X to pay clippers per 1,000 views?](https://okdata.online/answers/clipper-payout-view-tracking/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

- [Check your YouTube subscriber count: the public count is shortened, and spam and closed accounts are removed from it (YouTube Help)](https://support.google.com/youtube/answer/6051134) (read 2026-12-09)

Where people asked this (read 2026-12-09): 

- https://support.google.com/youtube/answer/6051134

Updated 2026-12-09
