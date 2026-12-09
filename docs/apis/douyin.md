# Douyin API

> China’s TikTok: videos, accounts, comments, live rooms and the hot search board.

Canonical page: https://okdata.online/apis/douyin/

58 endpoints, $0.002 to $0.058 per call. Region: Mainland China. No Douyin login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Douyin video search](https://okdata.online/apis/douyin/videos/search/) | `douyin.videos.search` | Post[] | $0.02 per call · about 20 videos per page |
| [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) | `douyin.videos.get` | Post | $0.002 per call |
| [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) | `douyin.videos.comments.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Douyin account profile](https://okdata.online/apis/douyin/users/get/) | `douyin.users.get` | Account | $0.002 per call |
| [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) | `douyin.users.videos.list` | Post[] | $0.002 per call · about 20 videos per page |
| [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) | `douyin.trends.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) | `douyin.xingtu.creators.search` | Creator[] | $0.004 per call · about 20 creators per page |
| [Douyin Xingtu creator rate card](https://okdata.online/apis/douyin/xingtu/creators/rates/get/) | `douyin.xingtu.creators.rates.get` | CreatorRate | $0.04 per call |
| [Douyin comment replies](https://okdata.online/apis/douyin/comments/replies/list/) | `douyin.comments.replies.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Douyin hashtag videos](https://okdata.online/apis/douyin/hashtags/videos/list/) | `douyin.hashtags.videos.list` | Post[] | $0.002 per call · about 10 videos per page |
| [Douyin account search](https://okdata.online/apis/douyin/users/search/) | `douyin.users.search` | Account[] | $0.002 per call · about 30 accounts per page |
| [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/) | `douyin.videos.metrics` | Post | $0.002 per call |
| [Douyin related videos](https://okdata.online/apis/douyin/videos/related/) | `douyin.videos.related` | Post[] | $0.002 per call · about 10 videos per page |
| [Douyin video boards](https://okdata.online/apis/douyin/videos/trending/) | `douyin.videos.trending` | Post[] | $0.002 per call · about 9 videos per page |
| [Douyin search suggestions](https://okdata.online/apis/douyin/keywords/related/) | `douyin.keywords.related` | KeywordRelated[] | $0.02 per call · about 10 results per page |
| [Douyin index: brand trends](https://okdata.online/apis/douyin/index/brands/history/) | `douyin.index.brands.history` | BrandHistory | $0.002 per call |
| [Douyin index: brand vs industry](https://okdata.online/apis/douyin/index/brands/metrics/) | `douyin.index.brands.metrics` | BrandMetrics | $0.002 per call |
| [Douyin index: account top videos](https://okdata.online/apis/douyin/index/creators/videos/list/) | `douyin.index.creators.videos.list` | Post[] | $0.002 per call · about 20 videos per page |
| [Douyin index: account followers](https://okdata.online/apis/douyin/index/creators/audience/get/) | `douyin.index.creators.audience.get` | Audience | $0.002 per call |
| [Douyin index: account daily averages](https://okdata.online/apis/douyin/index/creators/metrics/) | `douyin.index.creators.metrics` | IndexCreatorMetrics | $0.002 per call |
| [Douyin index: keyword audience](https://okdata.online/apis/douyin/index/keywords/audience/get/) | `douyin.index.keywords.audience.get` | KeywordAudience | $0.002 per call |
| [Douyin index: keyword trends](https://okdata.online/apis/douyin/index/keywords/history/) | `douyin.index.keywords.history` | KeywordHistory[] | $0.006 per call · about 1 results per page |
| [Douyin index: related keywords](https://okdata.online/apis/douyin/index/keywords/related/) | `douyin.index.keywords.related` | KeywordRelated[] | $0.002 per call · about 170 results per page |
| [Douyin index: live hot topics](https://okdata.online/apis/douyin/index/trends/list/) | `douyin.index.trends.list` | Trend[] | $0.002 per call · about 30 board entries per page |
| [Douyin index: top videos for a keyword](https://okdata.online/apis/douyin/index/videos/search/) | `douyin.index.videos.search` | Post[] | $0.002 per call · about 20 videos per page |
| [Douyin account growth](https://okdata.online/apis/douyin/users/history/) | `douyin.users.history` | AccountHistory | $0.002 per call |
| [Douyin Xingtu creator profile](https://okdata.online/apis/douyin/xingtu/creators/get/) | `douyin.xingtu.creators.get` | Creator | $0.004 per call |
| [Douyin Xingtu creator audience](https://okdata.online/apis/douyin/xingtu/creators/audience/get/) | `douyin.xingtu.creators.audience.get` | Audience | $0.004 per call |
| [Douyin Xingtu creator reach](https://okdata.online/apis/douyin/xingtu/creators/metrics/) | `douyin.xingtu.creators.metrics` | XingtuCreatorMetrics | $0.004 per call |
| [Douyin Xingtu creator videos](https://okdata.online/apis/douyin/xingtu/creators/videos/list/) | `douyin.xingtu.creators.videos.list` | XingtuCreatorPost[] | $0.004 per call · about 20 videos per page |
| [Douyin Xingtu creator keywords](https://okdata.online/apis/douyin/xingtu/creators/keywords/get/) | `douyin.xingtu.creators.keywords.get` | XingtuCreatorKeywords | $0.002 per call |
| [Douyin Xingtu creator scores](https://okdata.online/apis/douyin/xingtu/creators/scores/get/) | `douyin.xingtu.creators.scores.get` | XingtuCreatorScores | $0.008 per call |
| [Douyin Xingtu creator content mix](https://okdata.online/apis/douyin/xingtu/creators/content_mix/get/) | `douyin.xingtu.creators.content_mix.get` | XingtuCreatorContentMix | $0.004 per call |
| [Douyin Xingtu creator conversion](https://okdata.online/apis/douyin/xingtu/creators/conversion/get/) | `douyin.xingtu.creators.conversion.get` | XingtuCreatorConversion | $0.004 per call |
| [Douyin Xingtu marketing calendar](https://okdata.online/apis/douyin/xingtu/campaigns/list/) | `douyin.xingtu.campaigns.list` | XingtuCampaign[] | $0.004 per call · about 40 results per page |
| [Douyin Xingtu video report](https://okdata.online/apis/douyin/xingtu/videos/get/) | `douyin.xingtu.videos.get` | Post | $0.004 per call |
| [Douyin live room](https://okdata.online/apis/douyin/live/rooms/get/) | `douyin.live.rooms.get` | LiveRoom | $0.002 per call |
| [Douyin account live status](https://okdata.online/apis/douyin/live/users/get/) | `douyin.live.users.get` | LiveRoom | $0.004 per call |
| [Douyin live streamer boards](https://okdata.online/apis/douyin/live/streamers/trending/) | `douyin.live.streamers.trending` | LiveStreamer[] | $0.006 per call · about 100 results per page |
| [Douyin streamer live figures](https://okdata.online/apis/douyin/live/streamers/metrics/) | `douyin.live.streamers.metrics` | LiveStreamer | $0.04 per call |
| [Douyin image post search](https://okdata.online/apis/douyin/image_posts/search/) | `douyin.image_posts.search` | Post[] | $0.058 per call · about 10 posts per page |
| [Douyin live search](https://okdata.online/apis/douyin/live/rooms/search/) | `douyin.live.rooms.search` | LiveRoom[] | $0.058 per call · about 10 results per page |
| [Douyin video transcript](https://okdata.online/apis/douyin/videos/transcript/get/) | `douyin.videos.transcript.get` | Transcript | $0.044 per call |
| [Douyin image post text](https://okdata.online/apis/douyin/notes/text/get/) | `douyin.notes.text.get` | MediaText | $0.007 per call |
| [Douyin video on-screen text](https://okdata.online/apis/douyin/videos/screen_text/get/) | `douyin.videos.screen_text.get` | MediaText | $0.011 per call |
| [Douyin hashtag search](https://okdata.online/apis/douyin/hashtags/search/) | `douyin.hashtags.search` | Topic[] | $0.02 per call · about 20 results per page |
| [Douyin music search](https://okdata.online/apis/douyin/music/search/) | `douyin.music.search` | Music[] | $0.02 per call · about 10 results per page |
| [Douyin music detail](https://okdata.online/apis/douyin/music/get/) | `douyin.music.get` | Music | $0.002 per call |
| [Douyin video and image files](https://okdata.online/apis/douyin/videos/media/get/) | `douyin.videos.media.get` | PostMedia | $0.002 per call |
| [Douyin hotspot boards](https://okdata.online/apis/douyin/hotspots/list/) | `douyin.hotspots.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Douyin trending hashtags](https://okdata.online/apis/douyin/hashtags/trending/) | `douyin.hashtags.trending` | Topic[] | $0.002 per call · about 20 results per page |
| [Douyin hot accounts](https://okdata.online/apis/douyin/users/trending/) | `douyin.users.trending` | Account[] | $0.002 per call · about 20 accounts per page |
| [Douyin music chart](https://okdata.online/apis/douyin/music/trending/) | `douyin.music.trending` | Music[] | $0.002 per call · about 50 results per page |
| [Douyin videos using a sound](https://okdata.online/apis/douyin/music/videos/list/) | `douyin.music.videos.list` | Post[] | $0.002 per call · about 20 videos per page |
| [Douyin collection detail](https://okdata.online/apis/douyin/mixes/get/) | `douyin.mixes.get` | ChannelsCollection | $0.002 per call |
| [Douyin collection videos](https://okdata.online/apis/douyin/mixes/videos/list/) | `douyin.mixes.videos.list` | Post[] | $0.002 per call · about 15 videos per page |
| [Douyin short drama detail](https://okdata.online/apis/douyin/series/get/) | `douyin.series.get` | ChannelsCollection | $0.002 per call |
| [Douyin short drama episodes](https://okdata.online/apis/douyin/series/videos/list/) | `douyin.series.videos.list` | Post[] | $0.002 per call · about 15 videos per page |

## Good for

- Content research: `douyin.videos.search`, `douyin.videos.get`, `douyin.hashtags.videos.list`, `douyin.videos.metrics`, `douyin.videos.related`, `douyin.videos.trending`, `douyin.keywords.related`, `douyin.index.creators.videos.list`, `douyin.index.keywords.related`, `douyin.index.videos.search`, `douyin.xingtu.creators.videos.list`, `douyin.image_posts.search`, `douyin.videos.transcript.get`, `douyin.notes.text.get`, `douyin.videos.screen_text.get`, `douyin.hashtags.search`, `douyin.music.search`, `douyin.music.get`, `douyin.videos.media.get`, `douyin.hashtags.trending`, `douyin.music.trending`, `douyin.music.videos.list`, `douyin.mixes.get`, `douyin.mixes.videos.list`, `douyin.series.get`, `douyin.series.videos.list`
- Competitor monitoring: `douyin.videos.search`, `douyin.videos.get`, `douyin.users.get`, `douyin.users.videos.list`, `douyin.users.search`, `douyin.videos.metrics`, `douyin.index.brands.history`, `douyin.index.brands.metrics`, `douyin.index.creators.videos.list`, `douyin.index.creators.audience.get`, `douyin.index.creators.metrics`, `douyin.users.history`, `douyin.xingtu.videos.get`, `douyin.live.rooms.get`, `douyin.live.users.get`, `douyin.live.rooms.search`, `douyin.mixes.get`, `douyin.mixes.videos.list`, `douyin.series.get`, `douyin.series.videos.list`
- Word of mouth: `douyin.videos.comments.list`, `douyin.comments.replies.list`
- Creator discovery: `douyin.users.get`, `douyin.xingtu.creators.search`, `douyin.xingtu.creators.rates.get`, `douyin.users.search`, `douyin.index.creators.audience.get`, `douyin.index.creators.metrics`, `douyin.users.history`, `douyin.xingtu.creators.get`, `douyin.xingtu.creators.audience.get`, `douyin.xingtu.creators.metrics`, `douyin.xingtu.creators.videos.list`, `douyin.xingtu.creators.keywords.get`, `douyin.xingtu.creators.scores.get`, `douyin.xingtu.creators.content_mix.get`, `douyin.xingtu.creators.conversion.get`, `douyin.xingtu.videos.get`, `douyin.live.streamers.trending`, `douyin.live.streamers.metrics`, `douyin.live.rooms.search`, `douyin.users.trending`
- Trend research: `douyin.trends.list`, `douyin.hashtags.videos.list`, `douyin.videos.related`, `douyin.videos.trending`, `douyin.keywords.related`, `douyin.index.brands.history`, `douyin.index.keywords.audience.get`, `douyin.index.keywords.history`, `douyin.index.keywords.related`, `douyin.index.trends.list`, `douyin.index.videos.search`, `douyin.xingtu.campaigns.list`, `douyin.live.streamers.trending`, `douyin.image_posts.search`, `douyin.hashtags.search`, `douyin.music.search`, `douyin.music.get`, `douyin.hotspots.list`, `douyin.hashtags.trending`, `douyin.users.trending`, `douyin.music.trending`, `douyin.music.videos.list`
- Product research: `douyin.index.keywords.audience.get`, `douyin.index.keywords.history`, `douyin.xingtu.creators.conversion.get`
- Transcripts: `douyin.videos.transcript.get`, `douyin.notes.text.get`, `douyin.videos.screen_text.get`
