# Facebook API

> Public posts by keyword, a page's posts, videos and reviews, the comments and replies under a post, and Facebook Answers pages.

Canonical page: https://okdata.online/apis/facebook/

17 endpoints, $0.0025 to $0.075 per call. Region: Global. No Facebook login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Facebook post search](https://okdata.online/apis/facebook/posts/search/) | `facebook.posts.search` | Post[] | $0.075 per call · about 10 posts per page |
| [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/) | `facebook.get.page` | Account | $0.075 per call |
| [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/) | `facebook.list.page_posts` | Post[] | $0.075 per call · about 3 posts per page |
| [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/) | `facebook.list.post_comments` | Comment[] | $0.075 per call · about 10 comments per page |
| [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/) | `facebook.videos.transcript.get` | Transcript | $0.005 per call |
| [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/) | `facebook.list.group_posts` | Post[] | $0.005 per call · about 5 posts per page |
| [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/) | `facebook.list.page_reels` | Post[] | $0.005 per call · about 10 posts per page |
| [Facebook post detail](https://okdata.online/apis/facebook/posts/get/) | `facebook.get.post` | Post | $0.005 per call |
| [Facebook Page search](https://okdata.online/apis/facebook/pages/search/) | `facebook.search.pages` | Account[] | $0.0035 per call · about 10 accounts per page |
| [Facebook Marketplace search](https://okdata.online/apis/facebook/marketplace/items/search/) | `facebook.search.marketplace_items` | Product[] | $0.0035 per call · about 20 products per page |
| [Facebook Marketplace listing](https://okdata.online/apis/facebook/marketplace/items/get/) | `facebook.get.marketplace_item` | Product | $0.0025 per call |
| [Facebook event](https://okdata.online/apis/facebook/events/get/) | `facebook.get.event` | Event | $0.0025 per call |
| [Facebook event search](https://okdata.online/apis/facebook/events/search/) | `facebook.search.events` | Event[] | $0.0025 per call · about 10 results per page |
| [Facebook Page events](https://okdata.online/apis/facebook/pages/events/list/) | `facebook.list.page_events` | Event[] | $0.0025 per call · about 8 results per page |
| [Facebook Page reviews](https://okdata.online/apis/facebook/pages/reviews/list/) | `facebook.list.page_reviews` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Facebook Answers page](https://okdata.online/apis/facebook/answers/get/) | `facebook.get.answer` | Serp | $0.005 per call |
| [Facebook page videos](https://okdata.online/apis/facebook/pages/videos/list/) | `facebook.list.page_videos` | Post[] | $0.005 per call · about 10 videos per page |

## Good for

- Content research: `facebook.posts.search`, `facebook.list.page_posts`, `facebook.videos.transcript.get`, `facebook.list.group_posts`, `facebook.list.page_reels`, `facebook.get.post`, `facebook.get.event`, `facebook.search.events`, `facebook.list.page_events`, `facebook.get.answer`, `facebook.list.page_videos`
- Word of mouth: `facebook.posts.search`, `facebook.list.post_comments`, `facebook.list.group_posts`, `facebook.list.page_reviews`, `facebook.get.answer`
- Competitor monitoring: `facebook.get.page`, `facebook.list.page_posts`, `facebook.list.page_reels`, `facebook.get.post`, `facebook.search.pages`, `facebook.get.event`, `facebook.search.events`, `facebook.list.page_events`, `facebook.list.page_reviews`, `facebook.list.page_videos`
- Transcripts: `facebook.videos.transcript.get`
- Creator discovery: `facebook.search.pages`
- Product research: `facebook.search.marketplace_items`, `facebook.get.marketplace_item`
