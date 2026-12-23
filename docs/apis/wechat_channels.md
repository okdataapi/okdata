# WeChat Channels API

> Channels videos, accounts, comments, live rooms and replays, without a QR login.

Canonical page: https://okdata.online/apis/wechat_channels/

21 endpoints, $0.022 to $0.19 per call. Region: Mainland China. No WeChat Channels login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) | `wechat_channels.search.videos` | Post[] | $0.022 per call · about 10 videos per page |
| [WeChat Channels account search](https://okdata.online/apis/wechat_channels/users/search/) | `wechat_channels.search.users` | Account[] | $0.022 per call · about 1 accounts per page |
| [WeChat Channels account profile](https://okdata.online/apis/wechat_channels/users/get/) | `wechat_channels.get.user` | Account | $0.022 per call |
| [WeChat Channels account videos](https://okdata.online/apis/wechat_channels/users/videos/list/) | `wechat_channels.list.user_videos` | Post[] | $0.045 per call · about 15 videos per page |
| [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/) | `wechat_channels.get.video` | Post | $0.022 per call |
| [WeChat Channels video comments](https://okdata.online/apis/wechat_channels/videos/comments/list/) | `wechat_channels.list.video_comments` | Comment[] | $0.022 per call · about 25 comments per page |
| [WeChat Channels comment replies](https://okdata.online/apis/wechat_channels/comments/replies/list/) | `wechat_channels.list.comment_replies` | Comment[] | $0.022 per call · about 20 comments per page |
| [WeChat Channels live replays](https://okdata.online/apis/wechat_channels/users/live_replays/list/) | `wechat_channels.list.user_live_replays` | Post[] | $0.022 per call · about 48 posts per page |
| [WeChat Channels video share link](https://okdata.online/apis/wechat_channels/videos/share_link/get/) | `wechat_channels.get.video_share_link` | ChannelsShareLink | $0.022 per call |
| [WeChat Channels account collections](https://okdata.online/apis/wechat_channels/users/collections/list/) | `wechat_channels.list.user_collections` | ChannelsCollection[] | $0.022 per call · about 7 results per page |
| [WeChat Channels collection videos](https://okdata.online/apis/wechat_channels/collections/videos/list/) | `wechat_channels.list.collection_videos` | Post[] | $0.022 per call · about 20 videos per page |
| [WeChat Channels video stats](https://okdata.online/apis/wechat_channels/videos/metrics/) | `wechat_channels.metrics.video` | Post | $0.022 per call |
| [Huxuan Channels creator profile](https://okdata.online/apis/wechat_channels/huxuan/creators/get/) | `wechat_channels.huxuan.creators.get` | Creator | $0.095 per call |
| [Huxuan Channels creator videos](https://okdata.online/apis/wechat_channels/huxuan/creators/videos/list/) | `wechat_channels.huxuan.creators.videos.list` | Post[] | $0.19 per call · about 20 videos per page |
| [Huxuan Channels video metrics](https://okdata.online/apis/wechat_channels/huxuan/videos/get/) | `wechat_channels.huxuan.videos.get` | Post | $0.095 per call |
| [Huxuan hot Channels videos](https://okdata.online/apis/wechat_channels/huxuan/videos/trending/) | `wechat_channels.huxuan.videos.trending` | Post[] | $0.095 per call · about 48 videos per page |
| [WeChat Channels account live status](https://okdata.online/apis/wechat_channels/live/users/get/) | `wechat_channels.live.users.get` | LiveRoom | $0.022 per call |
| [WeChat Channels live room](https://okdata.online/apis/wechat_channels/live/rooms/get/) | `wechat_channels.live.rooms.get` | LiveRoom | $0.022 per call |
| [WeChat Channels: search one account's videos](https://okdata.online/apis/wechat_channels/users/videos/search/) | `wechat_channels.search.user_videos` | Post[] | $0.022 per call · about 20 videos per page |
| [WeChat Channels video file](https://okdata.online/apis/wechat_channels/videos/media/get/) | `wechat_channels.get.video_media` | PostMedia | $0.022 per call |
| [WeChat Channels video transcript](https://okdata.online/apis/wechat_channels/videos/transcript/get/) | `wechat_channels.get.video_transcript` | Transcript | $0.19 per call |

## Good for

- Content research: `wechat_channels.search.videos`, `wechat_channels.list.user_videos`, `wechat_channels.get.video`, `wechat_channels.list.user_live_replays`, `wechat_channels.get.video_share_link`, `wechat_channels.list.user_collections`, `wechat_channels.list.collection_videos`, `wechat_channels.metrics.video`, `wechat_channels.huxuan.creators.videos.list`, `wechat_channels.huxuan.videos.get`, `wechat_channels.huxuan.videos.trending`, `wechat_channels.search.user_videos`, `wechat_channels.get.video_media`, `wechat_channels.get.video_transcript`
- Competitor monitoring: `wechat_channels.search.videos`, `wechat_channels.search.users`, `wechat_channels.get.user`, `wechat_channels.list.user_videos`, `wechat_channels.get.video`, `wechat_channels.list.user_live_replays`, `wechat_channels.list.user_collections`, `wechat_channels.list.collection_videos`, `wechat_channels.metrics.video`, `wechat_channels.live.users.get`, `wechat_channels.live.rooms.get`, `wechat_channels.search.user_videos`
- Creator discovery: `wechat_channels.search.users`, `wechat_channels.get.user`, `wechat_channels.huxuan.creators.get`, `wechat_channels.huxuan.creators.videos.list`
- Word of mouth: `wechat_channels.list.video_comments`, `wechat_channels.list.comment_replies`
- Trend research: `wechat_channels.huxuan.videos.trending`
- Transcripts: `wechat_channels.get.video_transcript`
