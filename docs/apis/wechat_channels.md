# WeChat Channels API

> Channels videos, accounts, comments, live rooms and replays, without a QR login.

Canonical page: https://okdata.online/apis/wechat_channels/

19 endpoints, $0.015 to $0.143 per call. Region: Mainland China. No WeChat Channels login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) | `wechat_channels.videos.search` | Post[] | $0.02 per call · about 10 videos per page |
| [WeChat Channels account search](https://okdata.online/apis/wechat_channels/users/search/) | `wechat_channels.users.search` | Account[] | $0.02 per call · about 1 accounts per page |
| [WeChat Channels account profile](https://okdata.online/apis/wechat_channels/users/get/) | `wechat_channels.users.get` | Account | $0.02 per call |
| [WeChat Channels account videos](https://okdata.online/apis/wechat_channels/users/videos/list/) | `wechat_channels.users.videos.list` | Post[] | $0.04 per call · about 15 videos per page |
| [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/) | `wechat_channels.videos.get` | Post | $0.02 per call |
| [WeChat Channels video comments](https://okdata.online/apis/wechat_channels/videos/comments/list/) | `wechat_channels.videos.comments.list` | Comment[] | $0.015 per call · about 25 comments per page |
| [WeChat Channels comment replies](https://okdata.online/apis/wechat_channels/comments/replies/list/) | `wechat_channels.comments.replies.list` | Comment[] | $0.015 per call · about 20 comments per page |
| [WeChat Channels live replays](https://okdata.online/apis/wechat_channels/users/live_replays/list/) | `wechat_channels.users.live_replays.list` | Post[] | $0.02 per call · about 48 posts per page |
| [WeChat Channels video share link](https://okdata.online/apis/wechat_channels/videos/share_link/get/) | `wechat_channels.videos.share_link.get` | ChannelsShareLink | $0.02 per call |
| [WeChat Channels account collections](https://okdata.online/apis/wechat_channels/users/collections/list/) | `wechat_channels.users.collections.list` | ChannelsCollection[] | $0.02 per call · about 7 results per page |
| [WeChat Channels collection videos](https://okdata.online/apis/wechat_channels/collections/videos/list/) | `wechat_channels.collections.videos.list` | Post[] | $0.02 per call · about 20 videos per page |
| [WeChat Channels video stats](https://okdata.online/apis/wechat_channels/videos/metrics/) | `wechat_channels.videos.metrics` | Post | $0.015 per call |
| [Huxuan Channels creator search](https://okdata.online/apis/wechat_channels/huxuan/creators/search/) | `wechat_channels.huxuan.creators.search` | Creator[] | $0.143 per call · about 20 creators per page |
| [Huxuan Channels creator profile](https://okdata.online/apis/wechat_channels/huxuan/creators/get/) | `wechat_channels.huxuan.creators.get` | Creator | $0.086 per call |
| [Huxuan Channels creator videos](https://okdata.online/apis/wechat_channels/huxuan/creators/videos/list/) | `wechat_channels.huxuan.creators.videos.list` | Post[] | $0.143 per call · about 20 videos per page |
| [Huxuan Channels video metrics](https://okdata.online/apis/wechat_channels/huxuan/videos/get/) | `wechat_channels.huxuan.videos.get` | Post | $0.086 per call |
| [Huxuan hot Channels videos](https://okdata.online/apis/wechat_channels/huxuan/videos/trending/) | `wechat_channels.huxuan.videos.trending` | Post[] | $0.086 per call · about 48 videos per page |
| [WeChat Channels account live status](https://okdata.online/apis/wechat_channels/live/users/get/) | `wechat_channels.live.users.get` | LiveRoom | $0.02 per call |
| [WeChat Channels live room](https://okdata.online/apis/wechat_channels/live/rooms/get/) | `wechat_channels.live.rooms.get` | LiveRoom | $0.02 per call |

## Good for

- Content research: `wechat_channels.videos.search`, `wechat_channels.users.videos.list`, `wechat_channels.videos.get`, `wechat_channels.users.live_replays.list`, `wechat_channels.videos.share_link.get`, `wechat_channels.users.collections.list`, `wechat_channels.collections.videos.list`, `wechat_channels.videos.metrics`, `wechat_channels.huxuan.creators.videos.list`, `wechat_channels.huxuan.videos.get`, `wechat_channels.huxuan.videos.trending`
- Competitor monitoring: `wechat_channels.videos.search`, `wechat_channels.users.search`, `wechat_channels.users.get`, `wechat_channels.users.videos.list`, `wechat_channels.videos.get`, `wechat_channels.users.live_replays.list`, `wechat_channels.users.collections.list`, `wechat_channels.collections.videos.list`, `wechat_channels.videos.metrics`, `wechat_channels.live.users.get`, `wechat_channels.live.rooms.get`
- Creator discovery: `wechat_channels.users.search`, `wechat_channels.users.get`, `wechat_channels.huxuan.creators.search`, `wechat_channels.huxuan.creators.get`, `wechat_channels.huxuan.creators.videos.list`
- Word of mouth: `wechat_channels.videos.comments.list`, `wechat_channels.comments.replies.list`
- Trend research: `wechat_channels.huxuan.videos.trending`
