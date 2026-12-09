# Kuaishou API

> Videos, accounts, comments, live rooms and the hot list.

Canonical page: https://okdata.online/apis/kuaishou/

16 endpoints, $0.002 to $0.044 per call. Region: Mainland China. No Kuaishou login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) | `kuaishou.videos.search` | Post[] | $0.02 per call · about 10 videos per page |
| [Kuaishou video detail](https://okdata.online/apis/kuaishou/videos/get/) | `kuaishou.videos.get` | Post | $0.002 per call |
| [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/) | `kuaishou.videos.comments.list` | Comment[] | $0.002 per call · about 10 comments per page |
| [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/) | `kuaishou.comments.replies.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/) | `kuaishou.users.get` | Account | $0.02 per call |
| [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/) | `kuaishou.users.search` | Account[] | $0.02 per call · about 20 accounts per page |
| [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/) | `kuaishou.users.videos.list` | Post[] | $0.02 per call · about 20 videos per page |
| [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/) | `kuaishou.trends.list` | Trend[] | $0.002 per call · about 51 board entries per page |
| [Kuaishou account live status](https://okdata.online/apis/kuaishou/live/users/get/) | `kuaishou.live.users.get` | LiveRoom | $0.002 per call |
| [Kuaishou live boards](https://okdata.online/apis/kuaishou/live/rooms/trending/) | `kuaishou.live.rooms.trending` | LiveRoom[] | $0.002 per call · about 50 results per page |
| [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/) | `kuaishou.live.products.trending` | Product[] | $0.002 per call · about 50 products per page |
| [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/) | `kuaishou.videos.transcript.get` | Transcript | $0.044 per call |
| [Kuaishou video files](https://okdata.online/apis/kuaishou/videos/media/get/) | `kuaishou.videos.media.get` | PostMedia | $0.002 per call |
| [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/) | `kuaishou.hotspots.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/) | `kuaishou.brands.trending` | Trend[] | $0.002 per call · about 50 board entries per page |
| [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/) | `kuaishou.music.trending` | Music[] | $0.002 per call · about 25 results per page |

## Good for

- Content research: `kuaishou.videos.search`, `kuaishou.videos.get`, `kuaishou.videos.transcript.get`, `kuaishou.videos.media.get`, `kuaishou.music.trending`
- Competitor monitoring: `kuaishou.videos.search`, `kuaishou.videos.get`, `kuaishou.users.get`, `kuaishou.users.search`, `kuaishou.users.videos.list`, `kuaishou.live.users.get`, `kuaishou.brands.trending`
- Word of mouth: `kuaishou.videos.comments.list`, `kuaishou.comments.replies.list`
- Creator discovery: `kuaishou.users.get`, `kuaishou.users.search`, `kuaishou.live.rooms.trending`
- Trend research: `kuaishou.trends.list`, `kuaishou.live.rooms.trending`, `kuaishou.live.products.trending`, `kuaishou.hotspots.list`, `kuaishou.brands.trending`, `kuaishou.music.trending`
- Product research: `kuaishou.live.products.trending`
- Transcripts: `kuaishou.videos.transcript.get`
