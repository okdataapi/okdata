# TikTok API

> Videos, accounts, comments and LIVE worldwide, and where an account's followers are by country.

Canonical page: https://okdata.online/apis/tiktok/

56 endpoints, $0.0025 to $0.12 per call. Region: Global. No TikTok login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) | `tiktok.search.videos` | Post[] | $0.0025 per call · about 30 videos per page |
| [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) | `tiktok.get.video` | Post | $0.0025 per call |
| [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) | `tiktok.list.video_comments` | Comment[] | $0.0025 per call · about 50 comments per page |
| [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) | `tiktok.get.user` | Account | $0.0025 per call |
| [TikTok Ads Library search](https://okdata.online/apis/tiktok/ads/search/) | `tiktok.search.ads` | Ad[] | $0.005 per call · about 12 ads per page |
| [TikTok Creative Center top ads](https://okdata.online/apis/tiktok/creative_center/ads/search/) | `tiktok.search.creative_center_ads` | Ad[] | $0.0025 per call · about 20 ads per page |
| [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) | `tiktok.search.shop_products` | Product[] | $0.005 per call · about 30 products per page |
| [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) | `tiktok.get.shop_product` | Product | $0.005 per call |
| [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) | `tiktok.list.shop_product_reviews` | Review[] | $0.005 per call · about 20 reviews per page |
| [TikTok video transcript](https://okdata.online/apis/tiktok/videos/transcript/get/) | `tiktok.get.video_transcript` | Transcript | $0.0025 per call |
| [TikTok comment replies](https://okdata.online/apis/tiktok/comments/replies/list/) | `tiktok.list.comment_replies` | Comment[] | $0.0025 per call · about 20 comments per page |
| [TikTok account search](https://okdata.online/apis/tiktok/users/search/) | `tiktok.search.users` | Account[] | $0.0025 per call · about 30 accounts per page |
| [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) | `tiktok.list.user_videos` | Post[] | $0.0025 per call · about 10 videos per page |
| [TikTok Creative Center top ad](https://okdata.online/apis/tiktok/creative_center/ads/get/) | `tiktok.get.creative_center_ad` | Ad | $0.0025 per call |
| [TikTok Shop seller products](https://okdata.online/apis/tiktok/shop/sellers/products/list/) | `tiktok.list.shop_seller_products` | Product[] | $0.0025 per call · about 20 products per page |
| [TikTok Shop seller ID from a store link](https://okdata.online/apis/tiktok/shop/sellers/resolve/) | `tiktok.resolve.shop_seller` | Shop | $0.0025 per call |
| [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/) | `tiktok.list.hashtag_videos` | Post[] | $0.0035 per call · about 20 videos per page |
| [TikTok hashtag detail](https://okdata.online/apis/tiktok/hashtags/get/) | `tiktok.get.hashtag` | Topic | $0.0025 per call |
| [TikTok account reposts](https://okdata.online/apis/tiktok/users/reposts/list/) | `tiktok.list.user_reposts` | Post[] | $0.0025 per call · about 30 posts per page |
| [TikTok account playlists](https://okdata.online/apis/tiktok/users/playlists/list/) | `tiktok.list.user_playlists` | ChannelsCollection[] | $0.0025 per call · about 30 results per page |
| [TikTok playlist videos](https://okdata.online/apis/tiktok/playlists/videos/list/) | `tiktok.list.playlist_videos` | Post[] | $0.0025 per call · about 30 videos per page |
| [TikTok LIVE search](https://okdata.online/apis/tiktok/live/rooms/search/) | `tiktok.search.live_rooms` | LiveRoom[] | $0.0025 per call · about 20 results per page |
| [TikTok photo post search](https://okdata.online/apis/tiktok/image_posts/search/) | `tiktok.search.image_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [TikTok similar accounts](https://okdata.online/apis/tiktok/users/related/) | `tiktok.related.users` | Account[] | $0.0025 per call · about 30 accounts per page |
| [TikTok search suggestions](https://okdata.online/apis/tiktok/suggestions/list/) | `tiktok.list.search_suggestions` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [TikTok Shop creator](https://okdata.online/apis/tiktok/shop/creators/get/) | `tiktok.get.shop_creator` | Creator | $0.0025 per call |
| [TikTok Explore videos](https://okdata.online/apis/tiktok/explore/videos/list/) | `tiktok.list.explore_videos` | Post[] | $0.0025 per call · about 16 videos per page |
| [TikTok account LIVE status](https://okdata.online/apis/tiktok/live/users/get/) | `tiktok.live.users.get` | LiveRoom | $0.0025 per call |
| [TikTok LIVE shopping bag](https://okdata.online/apis/tiktok/live/rooms/products/list/) | `tiktok.live.rooms.products.list` | Product[] | $0.0025 per call · about 15 products per page |
| [TikTok LIVE shopping ranking](https://okdata.online/apis/tiktok/live/streamers/trending/) | `tiktok.live.streamers.trending` | LiveStreamer[] | $0.0025 per call · about 99 results per page |
| [TikTok Shop hot sellers](https://okdata.online/apis/tiktok/shop/products/trending/) | `tiktok.shop.products.trending` | Product[] | $0.0025 per call · about 20 products per page |
| [TikTok Shop categories](https://okdata.online/apis/tiktok/shop/categories/list/) | `tiktok.shop.categories.list` | ProductCategory[] | $0.0025 per call · about 300 results per page |
| [TikTok Shop category products](https://okdata.online/apis/tiktok/shop/categories/products/list/) | `tiktok.shop.categories.products.list` | Product[] | $0.0025 per call · about 15 products per page |
| [TikTok video speech to text](https://okdata.online/apis/tiktok/videos/asr/get/) | `tiktok.videos.asr.get` | Transcript | $0.06 per call |
| [TikTok video files](https://okdata.online/apis/tiktok/videos/media/get/) | `tiktok.get.video_media` | PostMedia | $0.0025 per call |
| [TikTok trending hashtags](https://okdata.online/apis/tiktok/trends/hashtags/list/) | `tiktok.trends.hashtags.list` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [TikTok trending hashtags, past days](https://okdata.online/apis/tiktok/trends/hashtags/history/) | `tiktok.trends.hashtags.history` | Trend[] | $0.0025 per call · about 150 board entries per page |
| [TikTok music chart](https://okdata.online/apis/tiktok/trends/music/list/) | `tiktok.trends.music.list` | Music[] | $0.0025 per call · about 10 results per page |
| [TikTok hashtag search](https://okdata.online/apis/tiktok/hashtags/search/) | `tiktok.hashtags.search` | Topic[] | $0.0025 per call · about 20 results per page |
| [TikTok music search](https://okdata.online/apis/tiktok/music/search/) | `tiktok.music.search` | Music[] | $0.0025 per call · about 30 results per page |
| [TikTok music detail](https://okdata.online/apis/tiktok/music/get/) | `tiktok.get.music` | Music | $0.0025 per call |
| [TikTok videos using a sound](https://okdata.online/apis/tiktok/music/videos/list/) | `tiktok.list.music_videos` | Post[] | $0.0025 per call · about 15 videos per page |
| [TikTok trending searches](https://okdata.online/apis/tiktok/trends/keywords/list/) | `tiktok.trends.keywords.list` | Trend[] | $0.0025 per call · about 100 board entries per page |
| [TikTok Ads Library ad detail](https://okdata.online/apis/tiktok/ads/get/) | `tiktok.get.ad` | Ad | $0.005 per call |
| [TikTok trending feed](https://okdata.online/apis/tiktok/videos/trending/) | `tiktok.trending.videos` | Post[] | $0.005 per call · about 15 videos per page |
| [TikTok video stats by day](https://okdata.online/apis/tiktok/videos/metrics/) | `tiktok.metrics.video` | Post | $0.0025 per call |
| [TikTok fake view check](https://okdata.online/apis/tiktok/videos/fake_views/get/) | `tiktok.get.video_fake_views` | Post | $0.022 per call |
| [TikTok account milestones](https://okdata.online/apis/tiktok/users/milestones/get/) | `tiktok.history.user_milestones` | Account | $0.0025 per call |
| [TikTok place search](https://okdata.online/apis/tiktok/places/search/) | `tiktok.search.places` | Place[] | $0.0025 per call · about 20 results per page |
| [TikTok top videos board (US)](https://okdata.online/apis/tiktok/creative_center/videos/trending/) | `tiktok.trending.creative_center_videos` | Post[] | $0.0025 per call · about 50 videos per page |
| [TikTok trending hashtag figures](https://okdata.online/apis/tiktok/trends/hashtags/metrics/) | `tiktok.metrics.trending_hashtag` | Topic | $0.0025 per call |
| [TikTok LIVE rooms by category](https://okdata.online/apis/tiktok/live/rooms/recommended/) | `tiktok.list.recommended_lives` | LiveRoom[] | $0.0025 per call · about 12 results per page |
| [TikTok Shop search suggestions](https://okdata.online/apis/tiktok/shop/suggestions/list/) | `tiktok.list.shop_search_suggestions` | Trend[] | $0.0025 per call · about 20 board entries per page |
| [TikTok top ad second by second](https://okdata.online/apis/tiktok/creative_center/ads/metrics/) | `tiktok.metrics.creative_center_ad` | Ad | $0.0025 per call |
| [TikTok video comment keywords](https://okdata.online/apis/tiktok/videos/comment_keywords/list/) | `tiktok.list.video_comment_keywords` | Trend[] | $0.0025 per call · about 20 board entries per page |
| [TikTok account followers by country](https://okdata.online/apis/tiktok/users/audience/get/) | `tiktok.get.user_audience` | Audience | $0.12 per call |

## Good for

- Content research: `tiktok.search.videos`, `tiktok.search.creative_center_ads`, `tiktok.get.video_transcript`, `tiktok.list.user_videos`, `tiktok.get.creative_center_ad`, `tiktok.list.hashtag_videos`, `tiktok.get.hashtag`, `tiktok.list.user_reposts`, `tiktok.list.user_playlists`, `tiktok.list.playlist_videos`, `tiktok.search.image_posts`, `tiktok.list.search_suggestions`, `tiktok.list.explore_videos`, `tiktok.videos.asr.get`, `tiktok.get.video_media`, `tiktok.trends.hashtags.list`, `tiktok.trends.hashtags.history`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.get.music`, `tiktok.list.music_videos`, `tiktok.trending.videos`, `tiktok.metrics.video`, `tiktok.search.places`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.trending_hashtag`, `tiktok.list.video_comment_keywords`
- Trend research: `tiktok.search.videos`, `tiktok.list.hashtag_videos`, `tiktok.get.hashtag`, `tiktok.search.image_posts`, `tiktok.list.search_suggestions`, `tiktok.list.explore_videos`, `tiktok.live.streamers.trending`, `tiktok.shop.products.trending`, `tiktok.trends.hashtags.list`, `tiktok.trends.hashtags.history`, `tiktok.trends.music.list`, `tiktok.hashtags.search`, `tiktok.music.search`, `tiktok.list.music_videos`, `tiktok.trends.keywords.list`, `tiktok.trending.videos`, `tiktok.search.places`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.trending_hashtag`, `tiktok.list.recommended_lives`, `tiktok.list.shop_search_suggestions`
- Competitor monitoring: `tiktok.get.video`, `tiktok.get.user`, `tiktok.search.ads`, `tiktok.search.shop_products`, `tiktok.get.shop_product`, `tiktok.search.users`, `tiktok.list.user_videos`, `tiktok.list.shop_seller_products`, `tiktok.resolve.shop_seller`, `tiktok.list.user_reposts`, `tiktok.list.user_playlists`, `tiktok.list.playlist_videos`, `tiktok.search.live_rooms`, `tiktok.related.users`, `tiktok.live.users.get`, `tiktok.live.rooms.products.list`, `tiktok.get.ad`, `tiktok.metrics.video`, `tiktok.get.video_fake_views`, `tiktok.history.user_milestones`
- Word of mouth: `tiktok.list.video_comments`, `tiktok.list.shop_product_reviews`, `tiktok.list.comment_replies`, `tiktok.list.video_comment_keywords`
- Creator discovery: `tiktok.get.user`, `tiktok.search.users`, `tiktok.search.live_rooms`, `tiktok.related.users`, `tiktok.get.shop_creator`, `tiktok.live.streamers.trending`, `tiktok.get.video_fake_views`, `tiktok.history.user_milestones`, `tiktok.list.recommended_lives`, `tiktok.get.user_audience`
- Ad intelligence: `tiktok.search.ads`, `tiktok.search.creative_center_ads`, `tiktok.get.creative_center_ad`, `tiktok.get.ad`, `tiktok.trending.creative_center_videos`, `tiktok.metrics.creative_center_ad`
- Product research: `tiktok.search.shop_products`, `tiktok.get.shop_product`, `tiktok.list.shop_product_reviews`, `tiktok.list.shop_seller_products`, `tiktok.resolve.shop_seller`, `tiktok.get.shop_creator`, `tiktok.live.rooms.products.list`, `tiktok.shop.products.trending`, `tiktok.shop.categories.list`, `tiktok.shop.categories.products.list`, `tiktok.list.shop_search_suggestions`
- Transcripts: `tiktok.get.video_transcript`, `tiktok.videos.asr.get`
