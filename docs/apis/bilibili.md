# Bilibili API

> Videos, comments, live rooms and the popular board.

Canonical page: https://okdata.online/apis/bilibili/

20 endpoints, $0.002 to $0.058 per call. Region: Mainland China. No Bilibili login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) | `bilibili.videos.search` | Post[] | $0.002 per call · about 20 videos per page |
| [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) | `bilibili.videos.get` | Post | $0.002 per call |
| [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) | `bilibili.videos.comments.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) | `bilibili.trends.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) | `bilibili.users.get` | Account | $0.002 per call |
| [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/) | `bilibili.users.videos.list` | Post[] | $0.002 per call · about 30 videos per page |
| [Bilibili comment replies](https://okdata.online/apis/bilibili/comments/replies/list/) | `bilibili.comments.replies.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/) | `bilibili.videos.trending` | Post[] | $0.002 per call · about 20 videos per page |
| [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) | `bilibili.huahuo.creators.search` | Creator[] | $0.024 per call · about 20 creators per page |
| [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) | `bilibili.huahuo.creators.get` | Creator | $0.012 per call |
| [Bilibili Huahuo follower history](https://okdata.online/apis/bilibili/huahuo/creators/followers/history/) | `bilibili.huahuo.creators.followers.history` | FollowerHistory | $0.012 per call |
| [Bilibili Huahuo similar creators](https://okdata.online/apis/bilibili/huahuo/creators/similar/) | `bilibili.huahuo.creators.similar` | Creator[] | $0.012 per call · about 20 creators per page |
| [Bilibili Huahuo creator rankings](https://okdata.online/apis/bilibili/huahuo/creators/rankings/) | `bilibili.huahuo.creators.rankings` | Creator[] | $0.012 per call · about 50 creators per page |
| [Bilibili live room](https://okdata.online/apis/bilibili/live/rooms/get/) | `bilibili.live.rooms.get` | LiveRoom | $0.002 per call |
| [Bilibili account live status](https://okdata.online/apis/bilibili/live/users/get/) | `bilibili.live.users.get` | LiveRoom | $0.002 per call |
| [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/) | `bilibili.videos.danmaku.list` | Danmaku[] | $0.058 per call · about 20 results per page |
| [Bilibili video subtitles](https://okdata.online/apis/bilibili/videos/transcript/get/) | `bilibili.videos.transcript.get` | Transcript | $0.004 per call |
| [Bilibili video speech to text](https://okdata.online/apis/bilibili/videos/asr/get/) | `bilibili.videos.asr.get` | Transcript | $0.046 per call |
| [Bilibili account search](https://okdata.online/apis/bilibili/users/search/) | `bilibili.users.search` | Account[] | $0.002 per call · about 20 accounts per page |
| [Bilibili video and audio tracks](https://okdata.online/apis/bilibili/videos/media/get/) | `bilibili.videos.media.get` | PostMedia | $0.004 per call |

## Good for

- Content research: `bilibili.videos.search`, `bilibili.users.videos.list`, `bilibili.videos.trending`, `bilibili.videos.danmaku.list`, `bilibili.videos.transcript.get`, `bilibili.videos.asr.get`, `bilibili.videos.media.get`
- Competitor monitoring: `bilibili.videos.get`, `bilibili.users.get`, `bilibili.users.videos.list`, `bilibili.huahuo.creators.followers.history`, `bilibili.live.rooms.get`, `bilibili.live.users.get`, `bilibili.users.search`
- Word of mouth: `bilibili.videos.comments.list`, `bilibili.comments.replies.list`, `bilibili.videos.danmaku.list`
- Trend research: `bilibili.trends.list`, `bilibili.videos.trending`
- Creator discovery: `bilibili.users.get`, `bilibili.huahuo.creators.search`, `bilibili.huahuo.creators.get`, `bilibili.huahuo.creators.followers.history`, `bilibili.huahuo.creators.similar`, `bilibili.huahuo.creators.rankings`, `bilibili.users.search`
- Transcripts: `bilibili.videos.transcript.get`, `bilibili.videos.asr.get`
