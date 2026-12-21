# Bilibili API

> Videos, comments, live rooms and the popular board.

Canonical page: https://okdata.online/apis/bilibili/

28 endpoints, $0.0025 to $0.075 per call. Region: Mainland China. No Bilibili login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) | `bilibili.search.videos` | Post[] | $0.0025 per call · about 20 videos per page |
| [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) | `bilibili.get.video` | Post | $0.0025 per call |
| [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) | `bilibili.list.video_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Bilibili dynamic detail](https://okdata.online/apis/bilibili/dynamics/get/) | `bilibili.get.dynamic` | Post | $0.0025 per call |
| [Bilibili dynamic comments](https://okdata.online/apis/bilibili/dynamics/comments/list/) | `bilibili.list.dynamic_comments` | Comment[] | $0.0035 per call · about 20 comments per page |
| [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) | `bilibili.list.trends` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) | `bilibili.get.user` | Account | $0.0025 per call |
| [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/) | `bilibili.list.user_videos` | Post[] | $0.0025 per call · about 30 videos per page |
| [Bilibili comment replies](https://okdata.online/apis/bilibili/comments/replies/list/) | `bilibili.list.comment_replies` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/) | `bilibili.trending.videos` | Post[] | $0.0025 per call · about 20 videos per page |
| [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) | `bilibili.huahuo.creators.search` | Creator[] | $0.028 per call · about 20 creators per page |
| [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) | `bilibili.huahuo.creators.get` | Creator | $0.016 per call |
| [Bilibili Huahuo follower history](https://okdata.online/apis/bilibili/huahuo/creators/followers/history/) | `bilibili.huahuo.creators.followers.history` | FollowerHistory | $0.016 per call |
| [Bilibili Huahuo similar creators](https://okdata.online/apis/bilibili/huahuo/creators/similar/) | `bilibili.huahuo.creators.similar` | Creator[] | $0.016 per call · about 20 creators per page |
| [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/) | `bilibili.huahuo.creators.rankings` | Creator[] | $0.016 per call · about 50 creators per page |
| [Bilibili live room](https://okdata.online/apis/bilibili/live/rooms/get/) | `bilibili.live.rooms.get` | LiveRoom | $0.0025 per call |
| [Bilibili account live status](https://okdata.online/apis/bilibili/live/users/get/) | `bilibili.live.users.get` | LiveRoom | $0.0025 per call |
| [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/) | `bilibili.list.video_danmaku` | Danmaku[] | $0.075 per call |
| [Bilibili video subtitles](https://okdata.online/apis/bilibili/videos/transcript/get/) | `bilibili.get.video_transcript` | Transcript | $0.005 per call |
| [Bilibili video speech to text](https://okdata.online/apis/bilibili/videos/asr/get/) | `bilibili.videos.asr.get` | Transcript | $0.06 per call |
| [Bilibili account search](https://okdata.online/apis/bilibili/users/search/) | `bilibili.search.users` | Account[] | $0.0025 per call · about 20 accounts per page |
| [Bilibili video and audio tracks](https://okdata.online/apis/bilibili/videos/media/get/) | `bilibili.get.video_media` | PostMedia | $0.005 per call |
| [Bilibili related videos](https://okdata.online/apis/bilibili/videos/related/list/) | `bilibili.related.videos` | Post[] | $0.06 per call · about 40 posts per page |
| [Bilibili weekly must-watch](https://okdata.online/apis/bilibili/videos/weekly/list/) | `bilibili.list.weekly_videos` | Post[] | $0.06 per call · about 50 posts per page |
| [Bilibili must-see classics](https://okdata.online/apis/bilibili/videos/classics/list/) | `bilibili.list.classic_videos` | Post[] | $0.06 per call · about 100 posts per page |
| [Bilibili account collections](https://okdata.online/apis/bilibili/users/collections/list/) | `bilibili.list.user_collections` | ChannelsCollection[] | $0.06 per call · about 20 results per page |
| [Bilibili collection videos](https://okdata.online/apis/bilibili/collections/videos/list/) | `bilibili.list.collection_videos` | Post[] | $0.06 per call · about 30 videos per page |
| [Bilibili dynamic comment replies](https://okdata.online/apis/bilibili/dynamics/comments/replies/list/) | `bilibili.list.dynamic_comment_replies` | Comment[] | $0.035 per call · about 20 comments per page |

## Good for

- Content research: `bilibili.search.videos`, `bilibili.get.dynamic`, `bilibili.list.user_videos`, `bilibili.trending.videos`, `bilibili.list.video_danmaku`, `bilibili.get.video_transcript`, `bilibili.videos.asr.get`, `bilibili.get.video_media`, `bilibili.related.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`
- Competitor monitoring: `bilibili.get.video`, `bilibili.get.dynamic`, `bilibili.get.user`, `bilibili.list.user_videos`, `bilibili.huahuo.creators.followers.history`, `bilibili.live.rooms.get`, `bilibili.live.users.get`, `bilibili.search.users`, `bilibili.related.videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`
- Word of mouth: `bilibili.list.video_comments`, `bilibili.list.dynamic_comments`, `bilibili.list.comment_replies`, `bilibili.list.video_danmaku`, `bilibili.list.dynamic_comment_replies`
- Trend research: `bilibili.list.trends`, `bilibili.trending.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`
- Creator discovery: `bilibili.get.user`, `bilibili.huahuo.creators.search`, `bilibili.huahuo.creators.get`, `bilibili.huahuo.creators.followers.history`, `bilibili.huahuo.creators.similar`, `bilibili.huahuo.creators.rankings`, `bilibili.search.users`
- Transcripts: `bilibili.get.video_transcript`, `bilibili.videos.asr.get`
