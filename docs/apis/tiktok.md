# TikTok API

> Videos, accounts, comments and LIVE worldwide.

Canonical page: https://okdata.online/apis/tiktok/

32 endpoints, $0.0013 to $0.044 per call. Region: Global. No TikTok login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) | `tiktok.videos.search` | Post[] | $0.002 per call · about 30 videos per page |
| [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) | `tiktok.videos.get` | Post | $0.002 per call |
| [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) | `tiktok.videos.comments.list` | Comment[] | $0.002 per call · about 50 comments per page |
| [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) | `tiktok.users.get` | Account | $0.002 per call |
| [TikTok Ads Library search](https://okdata.online/apis/tiktok/ads/search/) | `tiktok.ads.search` | Ad[] | $0.004 per call · about 12 ads per page |
| [TikTok Creative Center top ads](https://okdata.online/apis/tiktok/creative_center/ads/search/) | `tiktok.creative_center.ads.search` | Ad[] | $0.002 per call · about 20 ads per page |
| [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) | `tiktok.shop.products.search` | Product[] | $0.004 per call · about 20 products per page |
| [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) | `tiktok.shop.products.get` | Product | $0.003 per call |
| [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) | `tiktok.shop.products.reviews.list` | Review[] | $0.004 per call · about 20 reviews per page |
| [TikTok video transcript](https://okdata.online/apis/tiktok/videos/transcript/get/) | `tiktok.videos.transcript.get` | Transcript | $0.002 per call |
| [TikTok comment replies](https://okdata.online/apis/tiktok/comments/replies/list/) | `tiktok.comments.replies.list` | Comment[] | $0.002 per call · about 20 comments per page |
| [TikTok account search](https://okdata.online/apis/tiktok/users/search/) | `tiktok.users.search` | Account[] | $0.002 per call · about 30 accounts per page |
| [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) | `tiktok.users.videos.list` | Post[] | $0.002 per call · about 10 videos per page |
| [TikTok Creative Center top ad](https://okdata.online/apis/tiktok/creative_center/ads/get/) | `tiktok.creative_center.ads.get` | Ad | $0.002 per call |
| [TikTok Shop seller products](https://okdata.online/apis/tiktok/shop/sellers/products/list/) | `tiktok.shop.sellers.products.list` | Product[] | $0.002 per call · about 20 products per page |
| [TikTok account followers](https://okdata.online/apis/tiktok/users/followers/list/) | `tiktok.users.followers.list` | Account[] | $0.002 per call · about 20 accounts per page |
| [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/) | `tiktok.hashtags.videos.list` | Post[] | $0.003 per call · about 20 videos per page |
| [TikTok account LIVE status](https://okdata.online/apis/tiktok/live/users/get/) | `tiktok.live.users.get` | LiveRoom | $0.002 per call |
| [TikTok LIVE shopping bag](https://okdata.online/apis/tiktok/live/rooms/products/list/) | `tiktok.live.rooms.products.list` | Product[] | $0.002 per call · about 15 products per page |
| [TikTok LIVE shopping ranking](https://okdata.online/apis/tiktok/live/streamers/trending/) | `tiktok.live.streamers.trending` | LiveStreamer[] | $0.002 per call · about 99 results per page |
| [TikTok Shop hot sellers](https://okdata.online/apis/tiktok/shop/products/trending/) | `tiktok.shop.products.trending` | Product[] | $0.002 per call · about 20 products per page |
| [TikTok Shop categories](https://okdata.online/apis/tiktok/shop/categories/list/) | `tiktok.shop.categories.list` | ProductCategory[] | $0.002 per call · about 300 results per page |
| [TikTok Shop category products](https://okdata.online/apis/tiktok/shop/categories/products/list/) | `tiktok.shop.categories.products.list` | Product[] | $0.002 per call · about 15 products per page |
| [TikTok video speech to text](https://okdata.online/apis/tiktok/videos/asr/get/) | `tiktok.videos.asr.get` | Transcript | $0.044 per call |
| [TikTok video files](https://okdata.online/apis/tiktok/videos/media/get/) | `tiktok.videos.media.get` | PostMedia | $0.002 per call |
| [TikTok trending hashtags](https://okdata.online/apis/tiktok/trends/hashtags/list/) | `tiktok.trends.hashtags.list` | Trend[] | $0.002 per call · about 50 board entries per page |
| [TikTok music chart](https://okdata.online/apis/tiktok/trends/music/list/) | `tiktok.trends.music.list` | Music[] | $0.002 per call · about 10 results per page |
| [TikTok hashtag search](https://okdata.online/apis/tiktok/hashtags/search/) | `tiktok.hashtags.search` | Topic[] | $0.002 per call · about 20 results per page |
| [TikTok music search](https://okdata.online/apis/tiktok/music/search/) | `tiktok.music.search` | Music[] | $0.002 per call · about 30 results per page |
| [TikTok music detail](https://okdata.online/apis/tiktok/music/get/) | `tiktok.music.get` | Music | $0.0013 per call |
| [TikTok videos using a sound](https://okdata.online/apis/tiktok/music/videos/list/) | `tiktok.music.videos.list` | Post[] | $0.0013 per call · about 15 videos per page |
| [TikTok trending searches](https://okdata.online/apis/tiktok/trends/keywords/list/) | `tiktok.trends.keywords.list` | Trend[] | $0.002 per call · about 20 board entries per page |

## Good for

- Content research: `tiktok.videos.search`, `tiktok.creative_center.ads.search`, `tiktok.videos.transcript.get`, `tiktok.users.videos.list`, `tiktok.creative_center.ads.get`, `tiktok.hashtags.videos.list`, `tiktok.videos.asr.get`, `tiktok.videos.media.get`, `tiktok.trends.hashtags.list`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.music.get`, `tiktok.music.videos.list`
- Trend research: `tiktok.videos.search`, `tiktok.hashtags.videos.list`, `tiktok.live.streamers.trending`, `tiktok.shop.products.trending`, `tiktok.trends.hashtags.list`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.music.videos.list`, `tiktok.trends.keywords.list`
- Competitor monitoring: `tiktok.videos.get`, `tiktok.users.get`, `tiktok.ads.search`, `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.users.search`, `tiktok.users.videos.list`, `tiktok.shop.sellers.products.list`, `tiktok.users.followers.list`, `tiktok.live.users.get`, `tiktok.live.rooms.products.list`
- Word of mouth: `tiktok.videos.comments.list`, `tiktok.shop.products.reviews.list`, `tiktok.comments.replies.list`
- Creator discovery: `tiktok.users.get`, `tiktok.users.search`, `tiktok.users.followers.list`, `tiktok.live.streamers.trending`
- Ad intelligence: `tiktok.ads.search`, `tiktok.creative_center.ads.search`, `tiktok.creative_center.ads.get`
- Product research: `tiktok.shop.products.search`, `tiktok.shop.products.get`, `tiktok.shop.products.reviews.list`, `tiktok.shop.sellers.products.list`, `tiktok.live.rooms.products.list`, `tiktok.shop.products.trending`, `tiktok.shop.categories.list`, `tiktok.shop.categories.products.list`
- Transcripts: `tiktok.videos.transcript.get`, `tiktok.videos.asr.get`
