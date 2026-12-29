# Xiaohongshu (RedNote) API

> Lifestyle notes, creators and what people search for.

Canonical page: https://okdata.online/apis/xiaohongshu/

45 endpoints, $0.012 to $0.19 per call. Region: Mainland China. No Xiaohongshu (RedNote) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) | `xiaohongshu.search.notes` | Post[] | $0.045 per call · about 20 notes per page |
| [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) | `xiaohongshu.get.note` | Post | $0.045 per call |
| [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) | `xiaohongshu.list.note_comments` | Comment[] | $0.06 per call · about 10 comments per page |
| [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) | `xiaohongshu.get.user` | Account | $0.022 per call |
| [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) | `xiaohongshu.list.user_notes` | Post[] | $0.035 per call · about 20 notes per page |
| [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) | `xiaohongshu.list.trends` | Trend[] | $0.035 per call · about 20 board entries per page |
| [Xiaohongshu PGY creator search](https://okdata.online/apis/xiaohongshu/pgy/creators/search/) | `xiaohongshu.search.pgy_creators` | Creator[] | $0.045 per call · about 20 creators per page |
| [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) | `xiaohongshu.get.pgy_creator` | Creator | $0.045 per call |
| [Xiaohongshu shop product search](https://okdata.online/apis/xiaohongshu/shop/products/search/) | `xiaohongshu.search.shop_products` | Product[] | $0.022 per call · about 20 products per page |
| [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/) | `xiaohongshu.list.shop_product_reviews` | Review[] | $0.022 per call · about 20 reviews per page |
| [Xiaohongshu image search](https://okdata.online/apis/xiaohongshu/images/search/) | `xiaohongshu.search.images` | Post[] | $0.022 per call · about 20 posts per page |
| [Xiaohongshu comment replies](https://okdata.online/apis/xiaohongshu/comments/replies/list/) | `xiaohongshu.list.comment_replies` | Comment[] | $0.035 per call · about 5 comments per page |
| [Xiaohongshu topic notes](https://okdata.online/apis/xiaohongshu/topics/notes/list/) | `xiaohongshu.list.topic_notes` | Post[] | $0.035 per call · about 10 notes per page |
| [Xiaohongshu topic detail](https://okdata.online/apis/xiaohongshu/topics/get/) | `xiaohongshu.get.topic` | Topic | $0.022 per call |
| [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/) | `xiaohongshu.search.users` | Account[] | $0.035 per call · about 20 accounts per page |
| [Xiaohongshu shop product detail](https://okdata.online/apis/xiaohongshu/shop/products/get/) | `xiaohongshu.get.shop_product` | Product | $0.022 per call |
| [Xiaohongshu search suggestions](https://okdata.online/apis/xiaohongshu/keywords/related/) | `xiaohongshu.related.keywords` | KeywordRelated[] | $0.022 per call · about 10 results per page |
| [Xiaohongshu video note with its video](https://okdata.online/apis/xiaohongshu/videos/get/) | `xiaohongshu.get.video` | Post | $0.06 per call |
| [Xiaohongshu PGY keyword search index](https://okdata.online/apis/xiaohongshu/pgy/keywords/history/) | `xiaohongshu.history.pgy_keyword` | KeywordHistory | $0.045 per call |
| [Xiaohongshu PGY related keywords](https://okdata.online/apis/xiaohongshu/pgy/keywords/related/) | `xiaohongshu.related.pgy_keywords` | KeywordRelated[] | $0.045 per call · about 98 results per page |
| [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/) | `xiaohongshu.get.pgy_creator_audience` | Audience | $0.045 per call |
| [Xiaohongshu PGY creator note metrics](https://okdata.online/apis/xiaohongshu/pgy/creators/metrics/) | `xiaohongshu.metrics.pgy_creator` | PgyCreatorMetrics | $0.045 per call |
| [Xiaohongshu PGY creator notes](https://okdata.online/apis/xiaohongshu/pgy/creators/notes/list/) | `xiaohongshu.list.pgy_creator_notes` | PgyCreatorPost[] | $0.075 per call · about 8 notes per page |
| [Xiaohongshu PGY creator follower history](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/history/) | `xiaohongshu.history.pgy_creator_follower` | FollowerHistory | $0.045 per call |
| [Xiaohongshu PGY similar creators](https://okdata.online/apis/xiaohongshu/pgy/creators/related/) | `xiaohongshu.related.pgy_creators` | Creator[] | $0.045 per call · about 4 creators per page |
| [Xiaohongshu PGY trending notes](https://okdata.online/apis/xiaohongshu/pgy/notes/trending/) | `xiaohongshu.trending.pgy_notes` | Post[] | $0.045 per call · about 34 notes per page |
| [Xiaohongshu PGY creator costs and summary](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/metrics/) | `xiaohongshu.metrics.pgy_creator_cost` | PgyCreatorCosts | $0.045 per call |
| [Xiaohongshu PGY creator follower quality](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/metrics/) | `xiaohongshu.metrics.pgy_creator_follower` | PgyCreatorFollowers | $0.045 per call |
| [Xiaohongshu PGY creator core figures history](https://okdata.online/apis/xiaohongshu/pgy/creators/costs/history/) | `xiaohongshu.history.pgy_creator_cost` | PgyCreatorCostHistory | $0.045 per call |
| [Xiaohongshu PGY note figures](https://okdata.online/apis/xiaohongshu/pgy/notes/get/) | `xiaohongshu.get.pgy_note` | PgyNote | $0.045 per call |
| [Xiaohongshu low-follower breakout notes](https://okdata.online/apis/xiaohongshu/notes/breakouts/list/) | `xiaohongshu.notes.breakouts.list` | Post[] | $0.016 per call · about 50 posts per page |
| [RedNote video transcript](https://okdata.online/apis/xiaohongshu/videos/transcript/get/) | `xiaohongshu.get.video_transcript` | Transcript | $0.095 per call |
| [RedNote image note text](https://okdata.online/apis/xiaohongshu/notes/text/get/) | `xiaohongshu.notes.text.get` | MediaText | $0.075 per call |
| [RedNote video on-screen text](https://okdata.online/apis/xiaohongshu/videos/screen_text/get/) | `xiaohongshu.videos.screen_text.get` | MediaText | $0.06 per call |
| [RedNote image note files](https://okdata.online/apis/xiaohongshu/notes/media/get/) | `xiaohongshu.get.note_media` | PostMedia | $0.06 per call |
| [RedNote video note files](https://okdata.online/apis/xiaohongshu/videos/media/get/) | `xiaohongshu.get.video_media` | PostMedia | $0.06 per call |
| [Xiaohongshu home feed](https://okdata.online/apis/xiaohongshu/home/notes/list/) | `xiaohongshu.list.home_notes` | Post[] | $0.022 per call · about 20 notes per page |
| [Xiaohongshu PGY live sellers](https://okdata.online/apis/xiaohongshu/pgy/live_creators/search/) | `xiaohongshu.search.pgy_live_creators` | Creator[] | $0.045 per call · about 20 creators per page |
| [Xiaohongshu AI answer](https://okdata.online/apis/xiaohongshu/ai_answers/get/) | `xiaohongshu.get.ai_answer` | Serp | $0.19 per call |
| [Xiaohongshu hot accounts board](https://okdata.online/apis/xiaohongshu/users/trending/) | `xiaohongshu.trending.users` | Account[] | $0.022 per call · about 50 accounts per page |
| [Xiaohongshu creator inspirations](https://okdata.online/apis/xiaohongshu/inspirations/list/) | `xiaohongshu.list.inspirations` | Topic[] | $0.022 per call · about 30 results per page |
| [Xiaohongshu shop: related products](https://okdata.online/apis/xiaohongshu/shop/products/related/) | `xiaohongshu.related.shop_products` | Product[] | $0.022 per call · about 20 products per page |
| [Xiaohongshu shop product review summary](https://okdata.online/apis/xiaohongshu/shop/products/review_summary/get/) | `xiaohongshu.get.shop_product_review_summary` | ReviewSummary | $0.022 per call |
| [Xiaohongshu PGY note components](https://okdata.online/apis/xiaohongshu/pgy/notes/components/get/) | `xiaohongshu.get.pgy_note_components` | PgyNoteComponents | $0.045 per call |
| [Xiaohongshu hot searches](https://okdata.online/apis/xiaohongshu/hot_searches/list/) | `xiaohongshu.list.hot_searches` | Trend[] | $0.012 per call · about 20 board entries per page |

## Good for

- Content research: `xiaohongshu.search.notes`, `xiaohongshu.get.note`, `xiaohongshu.search.images`, `xiaohongshu.list.topic_notes`, `xiaohongshu.related.keywords`, `xiaohongshu.get.video`, `xiaohongshu.history.pgy_keyword`, `xiaohongshu.related.pgy_keywords`, `xiaohongshu.trending.pgy_notes`, `xiaohongshu.notes.breakouts.list`, `xiaohongshu.get.video_transcript`, `xiaohongshu.notes.text.get`, `xiaohongshu.videos.screen_text.get`, `xiaohongshu.get.note_media`, `xiaohongshu.get.video_media`, `xiaohongshu.list.home_notes`, `xiaohongshu.list.inspirations`
- Word of mouth: `xiaohongshu.search.notes`, `xiaohongshu.list.note_comments`, `xiaohongshu.list.shop_product_reviews`, `xiaohongshu.list.comment_replies`, `xiaohongshu.get.shop_product_review_summary`
- Competitor monitoring: `xiaohongshu.search.notes`, `xiaohongshu.get.note`, `xiaohongshu.get.user`, `xiaohongshu.list.user_notes`, `xiaohongshu.search.shop_products`, `xiaohongshu.search.users`, `xiaohongshu.get.shop_product`, `xiaohongshu.list.pgy_creator_notes`, `xiaohongshu.get.pgy_note`, `xiaohongshu.related.shop_products`, `xiaohongshu.get.pgy_note_components`
- Creator discovery: `xiaohongshu.get.user`, `xiaohongshu.list.user_notes`, `xiaohongshu.search.pgy_creators`, `xiaohongshu.get.pgy_creator`, `xiaohongshu.search.users`, `xiaohongshu.get.pgy_creator_audience`, `xiaohongshu.metrics.pgy_creator`, `xiaohongshu.list.pgy_creator_notes`, `xiaohongshu.history.pgy_creator_follower`, `xiaohongshu.related.pgy_creators`, `xiaohongshu.metrics.pgy_creator_cost`, `xiaohongshu.metrics.pgy_creator_follower`, `xiaohongshu.history.pgy_creator_cost`, `xiaohongshu.get.pgy_note`, `xiaohongshu.search.pgy_live_creators`, `xiaohongshu.trending.users`
- Trend research: `xiaohongshu.list.trends`, `xiaohongshu.search.images`, `xiaohongshu.list.topic_notes`, `xiaohongshu.get.topic`, `xiaohongshu.related.keywords`, `xiaohongshu.history.pgy_keyword`, `xiaohongshu.related.pgy_keywords`, `xiaohongshu.trending.pgy_notes`, `xiaohongshu.notes.breakouts.list`, `xiaohongshu.list.home_notes`, `xiaohongshu.get.ai_answer`, `xiaohongshu.trending.users`, `xiaohongshu.list.inspirations`, `xiaohongshu.list.hot_searches`
- Product research: `xiaohongshu.search.shop_products`, `xiaohongshu.list.shop_product_reviews`, `xiaohongshu.get.shop_product`, `xiaohongshu.related.shop_products`, `xiaohongshu.get.shop_product_review_summary`
- Transcripts: `xiaohongshu.get.video`, `xiaohongshu.get.video_transcript`, `xiaohongshu.notes.text.get`, `xiaohongshu.videos.screen_text.get`
- AI search visibility: `xiaohongshu.get.ai_answer`
- Ad intelligence: `xiaohongshu.get.pgy_note_components`
