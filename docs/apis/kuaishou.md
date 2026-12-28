# Kuaishou API

> Videos, accounts, comments, live rooms and the hot list, and shop products with their photo reviews and shops.

Canonical page: https://okdata.online/apis/kuaishou/

24 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Kuaishou login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) | `kuaishou.search.videos` | Post[] | $0.022 per call · about 10 videos per page |
| [Kuaishou video detail](https://okdata.online/apis/kuaishou/videos/get/) | `kuaishou.get.video` | Post | $0.0025 per call |
| [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/) | `kuaishou.list.video_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/) | `kuaishou.list.comment_replies` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/) | `kuaishou.get.user` | Account | $0.022 per call |
| [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/) | `kuaishou.search.users` | Account[] | $0.022 per call · about 20 accounts per page |
| [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/) | `kuaishou.list.user_videos` | Post[] | $0.022 per call · about 20 videos per page |
| [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/) | `kuaishou.list.trends` | Trend[] | $0.0025 per call · about 51 board entries per page |
| [Kuaishou account live status](https://okdata.online/apis/kuaishou/live/users/get/) | `kuaishou.live.users.get` | LiveRoom | $0.0025 per call |
| [Kuaishou live boards](https://okdata.online/apis/kuaishou/live/rooms/trending/) | `kuaishou.live.rooms.trending` | LiveRoom[] | $0.0025 per call · about 50 results per page |
| [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/) | `kuaishou.live.products.trending` | Product[] | $0.0025 per call · about 50 products per page |
| [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/) | `kuaishou.get.video_transcript` | Transcript | $0.06 per call |
| [Kuaishou video files](https://okdata.online/apis/kuaishou/videos/media/get/) | `kuaishou.get.video_media` | PostMedia | $0.0025 per call |
| [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/) | `kuaishou.hotspots.list` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/) | `kuaishou.brands.trending` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/) | `kuaishou.music.trending` | Music[] | $0.0025 per call · about 25 results per page |
| [Kuaishou live room search](https://okdata.online/apis/kuaishou/live/search/) | `kuaishou.search.live_rooms` | LiveRoom[] | $0.022 per call · about 10 results per page |
| [Kuaishou hot people board](https://okdata.online/apis/kuaishou/users/trending/) | `kuaishou.trending.users` | Account[] | $0.0025 per call · about 50 accounts per page |
| [Kuaishou featured feed](https://okdata.online/apis/kuaishou/home/videos/list/) | `kuaishou.list.home_videos` | Post[] | $0.0025 per call · about 4 videos per page |
| [Kuaishou music search](https://okdata.online/apis/kuaishou/music/search/) | `kuaishou.search.music` | Music[] | $0.022 per call · about 48 results per page |
| [Kuaishou picture post search](https://okdata.online/apis/kuaishou/images/search/) | `kuaishou.search.images` | Post[] | $0.022 per call · about 20 posts per page |
| [Kuaishou shop product](https://okdata.online/apis/kuaishou/products/get/) | `kuaishou.get.product` | Product | $0.035 per call |
| [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/) | `kuaishou.list.product_reviews` | Review[] | $0.035 per call · about 10 reviews per page |
| [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/) | `kuaishou.get.shop` | Shop | $0.012 per call |

## Good for

- Content research: `kuaishou.search.videos`, `kuaishou.get.video`, `kuaishou.get.video_transcript`, `kuaishou.get.video_media`, `kuaishou.music.trending`, `kuaishou.list.home_videos`, `kuaishou.search.music`, `kuaishou.search.images`
- Competitor monitoring: `kuaishou.search.videos`, `kuaishou.get.video`, `kuaishou.get.user`, `kuaishou.search.users`, `kuaishou.list.user_videos`, `kuaishou.live.users.get`, `kuaishou.brands.trending`, `kuaishou.search.live_rooms`, `kuaishou.get.product`, `kuaishou.get.shop`
- Word of mouth: `kuaishou.list.video_comments`, `kuaishou.list.comment_replies`, `kuaishou.list.product_reviews`
- Creator discovery: `kuaishou.get.user`, `kuaishou.search.users`, `kuaishou.live.rooms.trending`, `kuaishou.search.live_rooms`, `kuaishou.trending.users`
- Trend research: `kuaishou.list.trends`, `kuaishou.live.rooms.trending`, `kuaishou.live.products.trending`, `kuaishou.hotspots.list`, `kuaishou.brands.trending`, `kuaishou.music.trending`, `kuaishou.trending.users`, `kuaishou.list.home_videos`, `kuaishou.search.music`
- Product research: `kuaishou.live.products.trending`, `kuaishou.get.product`, `kuaishou.list.product_reviews`, `kuaishou.get.shop`
- Transcripts: `kuaishou.get.video_transcript`
