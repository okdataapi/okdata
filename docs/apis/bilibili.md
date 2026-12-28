# Bilibili API

> Videos, comments, live rooms and the popular board, and the anime and film library with its charts, every episode of a season and every review of a title.

Canonical page: https://okdata.online/apis/bilibili/

65 endpoints, $0.0025 to $0.095 per call. Region: Mainland China. No Bilibili login or cookies needed.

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
| [Bilibili anime or series](https://okdata.online/apis/bilibili/bangumi/get/) | `bilibili.get.bangumi` | MediaTitle | $0.0025 per call |
| [Bilibili episode comments](https://okdata.online/apis/bilibili/bangumi/comments/list/) | `bilibili.list.episode_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Bilibili account dynamics](https://okdata.online/apis/bilibili/users/dynamics/list/) | `bilibili.list.user_dynamics` | Post[] | $0.0025 per call · about 12 posts per page |
| [Bilibili game page](https://okdata.online/apis/bilibili/games/get/) | `bilibili.get.game` | Product | $0.0025 per call |
| [Bilibili game rating](https://okdata.online/apis/bilibili/games/review_summary/get/) | `bilibili.get.game_review_summary` | ReviewSummary | $0.0025 per call |
| [Bilibili game reviews](https://okdata.online/apis/bilibili/games/reviews/list/) | `bilibili.list.game_reviews` | Review[] | $0.0025 per call · about 10 reviews per page |
| [Bilibili game review replies](https://okdata.online/apis/bilibili/games/reviews/replies/list/) | `bilibili.list.game_review_replies` | Comment[] | $0.0025 per call · about 10 comments per page |
| [Bilibili game search](https://okdata.online/apis/bilibili/games/search/) | `bilibili.search.games` | Product[] | $0.0025 per call · about 20 products per page |
| [Bilibili game boards](https://okdata.online/apis/bilibili/games/trending/) | `bilibili.trending.games` | Product[] | $0.0025 per call · about 20 products per page |
| [Bilibili Huahuo product board](https://okdata.online/apis/bilibili/huahuo/products/trending/) | `bilibili.trending.huahuo_products` | Product[] | $0.016 per call · about 90 products per page |
| [Bilibili Huahuo video board](https://okdata.online/apis/bilibili/huahuo/videos/trending/) | `bilibili.trending.huahuo_videos` | Post[] | $0.016 per call · about 15 videos per page |
| [Bilibili game test schedule](https://okdata.online/apis/bilibili/games/tests/list/) | `bilibili.list.game_tests` | Product[] | $0.0025 per call · about 20 products per page |
| [Bilibili related games](https://okdata.online/apis/bilibili/games/related/list/) | `bilibili.related.games` | Product[] | $0.0025 per call · about 10 products per page |
| [Bilibili game guide search](https://okdata.online/apis/bilibili/games/guides/search/) | `bilibili.search.game_guides` | Post[] | $0.0025 per call · about 20 posts per page |
| [Bilibili home feed](https://okdata.online/apis/bilibili/home/videos/list/) | `bilibili.list.home_videos` | Post[] | $0.0025 per call · about 8 videos per page |
| [Bilibili Huahuo seeding creator board](https://okdata.online/apis/bilibili/huahuo/creators/seeding/trending/) | `bilibili.trending.huahuo_seeding_creators` | Creator[] | $0.016 per call · about 50 creators per page |
| [Bilibili Huahuo commerce creator board](https://okdata.online/apis/bilibili/huahuo/creators/commerce/trending/) | `bilibili.trending.huahuo_commerce_creators` | Creator[] | $0.016 per call · about 50 creators per page |
| [Bilibili Huahuo creators selling a product](https://okdata.online/apis/bilibili/huahuo/products/creators/list/) | `bilibili.list.huahuo_product_creators` | Creator[] | $0.016 per call · about 50 creators per page |
| [Bilibili Huahuo creator's recent videos](https://okdata.online/apis/bilibili/huahuo/creators/videos/list/) | `bilibili.list.huahuo_creator_videos` | Post[] | $0.016 per call · about 10 videos per page |
| [Bilibili Huahuo creator video figures](https://okdata.online/apis/bilibili/huahuo/creators/metrics/get/) | `bilibili.get.huahuo_creator_metrics` | HuahuoCreatorMetrics | $0.016 per call |
| [Bilibili Huahuo creator hit rates](https://okdata.online/apis/bilibili/huahuo/creators/highlights/get/) | `bilibili.get.huahuo_creator_highlights` | HuahuoCreatorMetrics | $0.016 per call |
| [Bilibili anime reviews](https://okdata.online/apis/bilibili/bangumi/reviews/list/) | `bilibili.list.bangumi_reviews` | Review[] | $0.005 per call · about 6 reviews per page |
| [Bilibili anime schedule](https://okdata.online/apis/bilibili/bangumi/schedule/list/) | `bilibili.list.bangumi_schedule` | MediaTitle[] | $0.095 per call · about 50 results per page |
| [Bilibili Manga charts](https://okdata.online/apis/bilibili/manga/trending/) | `bilibili.trending.manga` | MediaTitle[] | $0.095 per call · about 50 results per page |
| [Bilibili topic posts](https://okdata.online/apis/bilibili/topics/posts/list/) | `bilibili.list.topic_posts` | Post[] | $0.06 per call · about 20 posts per page |
| [Bilibili rankings](https://okdata.online/apis/bilibili/videos/ranking/list/) | `bilibili.list.video_ranking` | Post[] | $0.016 per call · about 100 posts per page |
| [Bilibili videos in a sub-section](https://okdata.online/apis/bilibili/categories/videos/list/) | `bilibili.list.category_videos` | Post[] | $0.028 per call · about 50 videos per page |
| [Bilibili live rooms now](https://okdata.online/apis/bilibili/live/rooms/list/) | `bilibili.list.live_rooms` | LiveRoom[] | $0.028 per call · about 30 results per page |
| [Bilibili topic search](https://okdata.online/apis/bilibili/topics/search/) | `bilibili.search.topics` | Topic[] | $0.06 per call · about 20 results per page |
| [Bilibili topic](https://okdata.online/apis/bilibili/topics/get/) | `bilibili.get.topic` | Topic | $0.0025 per call |
| [Bilibili search suggestions](https://okdata.online/apis/bilibili/keywords/related/) | `bilibili.related.keywords` | KeywordRelated[] | $0.0025 per call · about 10 results per page |
| [Bilibili's ticketed events](https://okdata.online/apis/bilibili/events/list/) | `bilibili.list.events` | Event[] | $0.028 per call · about 16 results per page |
| [Bilibili event and its tickets](https://okdata.online/apis/bilibili/events/get/) | `bilibili.get.event` | Event | $0.0025 per call |
| [Bilibili season episodes](https://okdata.online/apis/bilibili/bangumi/episodes/list/) | `bilibili.list.bangumi_episodes` | Post[] | $0.028 per call · about 20 posts per page |
| [Bilibili anime and film library](https://okdata.online/apis/bilibili/bangumi/library/list/) | `bilibili.list.bangumi_library` | MediaTitle[] | $0.045 per call · about 20 results per page |
| [Bilibili anime and film charts](https://okdata.online/apis/bilibili/bangumi/ranking/list/) | `bilibili.list.bangumi_ranking` | MediaTitle[] | $0.095 per call · about 100 results per page |
| [Bilibili anime reviews, all of them](https://okdata.online/apis/bilibili/bangumi/reviews/all/list/) | `bilibili.list.all_bangumi_reviews` | Review[] | $0.022 per call · about 20 reviews per page |

## Good for

- Content research: `bilibili.search.videos`, `bilibili.get.dynamic`, `bilibili.list.user_videos`, `bilibili.trending.videos`, `bilibili.list.video_danmaku`, `bilibili.get.video_transcript`, `bilibili.videos.asr.get`, `bilibili.get.video_media`, `bilibili.related.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`, `bilibili.get.bangumi`, `bilibili.list.episode_comments`, `bilibili.list.user_dynamics`, `bilibili.search.game_guides`, `bilibili.list.home_videos`, `bilibili.list.bangumi_reviews`, `bilibili.list.bangumi_schedule`, `bilibili.trending.manga`, `bilibili.list.topic_posts`, `bilibili.list.category_videos`, `bilibili.related.keywords`, `bilibili.list.bangumi_episodes`, `bilibili.list.bangumi_library`, `bilibili.list.bangumi_ranking`, `bilibili.list.all_bangumi_reviews`
- Competitor monitoring: `bilibili.get.video`, `bilibili.get.dynamic`, `bilibili.get.user`, `bilibili.list.user_videos`, `bilibili.huahuo.creators.followers.history`, `bilibili.live.rooms.get`, `bilibili.live.users.get`, `bilibili.search.users`, `bilibili.related.videos`, `bilibili.list.user_collections`, `bilibili.list.collection_videos`, `bilibili.list.user_dynamics`, `bilibili.get.game`, `bilibili.related.games`
- Word of mouth: `bilibili.list.video_comments`, `bilibili.list.dynamic_comments`, `bilibili.list.comment_replies`, `bilibili.list.video_danmaku`, `bilibili.list.dynamic_comment_replies`, `bilibili.list.episode_comments`, `bilibili.get.game_review_summary`, `bilibili.list.game_reviews`, `bilibili.list.game_review_replies`, `bilibili.list.bangumi_reviews`, `bilibili.list.all_bangumi_reviews`
- Trend research: `bilibili.list.trends`, `bilibili.trending.videos`, `bilibili.list.weekly_videos`, `bilibili.list.classic_videos`, `bilibili.get.bangumi`, `bilibili.trending.games`, `bilibili.trending.huahuo_products`, `bilibili.list.game_tests`, `bilibili.list.home_videos`, `bilibili.list.bangumi_schedule`, `bilibili.trending.manga`, `bilibili.list.topic_posts`, `bilibili.list.video_ranking`, `bilibili.list.category_videos`, `bilibili.list.live_rooms`, `bilibili.search.topics`, `bilibili.get.topic`, `bilibili.related.keywords`, `bilibili.list.events`, `bilibili.get.event`, `bilibili.list.bangumi_library`, `bilibili.list.bangumi_ranking`
- Creator discovery: `bilibili.get.user`, `bilibili.huahuo.creators.search`, `bilibili.huahuo.creators.get`, `bilibili.huahuo.creators.followers.history`, `bilibili.huahuo.creators.similar`, `bilibili.huahuo.creators.rankings`, `bilibili.search.users`, `bilibili.trending.huahuo_videos`, `bilibili.trending.huahuo_seeding_creators`, `bilibili.trending.huahuo_commerce_creators`, `bilibili.list.huahuo_product_creators`, `bilibili.list.huahuo_creator_videos`, `bilibili.get.huahuo_creator_metrics`, `bilibili.get.huahuo_creator_highlights`, `bilibili.list.live_rooms`
- Transcripts: `bilibili.get.video_transcript`, `bilibili.videos.asr.get`
- Product research: `bilibili.get.game`, `bilibili.get.game_review_summary`, `bilibili.list.game_reviews`, `bilibili.search.games`, `bilibili.trending.games`, `bilibili.trending.huahuo_products`, `bilibili.list.game_tests`, `bilibili.related.games`, `bilibili.search.game_guides`, `bilibili.trending.huahuo_commerce_creators`, `bilibili.list.huahuo_product_creators`
- Ad intelligence: `bilibili.trending.huahuo_videos`
