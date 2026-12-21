# Facebook API

> Public posts by keyword, a page's posts, and the comments and replies under a post.

Canonical page: https://okdata.online/apis/facebook/

7 endpoints, $0.005 to $0.075 per call. Region: Global. No Facebook login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Facebook post search](https://okdata.online/apis/facebook/posts/search/) | `facebook.posts.search` | Post[] | $0.075 per call · about 10 posts per page |
| [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/) | `facebook.get.page` | Account | $0.075 per call |
| [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/) | `facebook.list.page_posts` | Post[] | $0.075 per call · about 3 posts per page |
| [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/) | `facebook.videos.transcript.get` | Transcript | $0.005 per call |
| [Facebook group posts](https://okdata.online/apis/facebook/groups/posts/list/) | `facebook.list.group_posts` | Post[] | $0.005 per call · about 5 posts per page |
| [Facebook page reels](https://okdata.online/apis/facebook/pages/reels/list/) | `facebook.list.page_reels` | Post[] | $0.005 per call · about 10 posts per page |
| [Facebook post detail](https://okdata.online/apis/facebook/posts/get/) | `facebook.get.post` | Post | $0.005 per call |

## Good for

- Content research: `facebook.posts.search`, `facebook.list.page_posts`, `facebook.videos.transcript.get`, `facebook.list.group_posts`, `facebook.list.page_reels`, `facebook.get.post`
- Word of mouth: `facebook.posts.search`, `facebook.list.group_posts`
- Competitor monitoring: `facebook.get.page`, `facebook.list.page_posts`, `facebook.list.page_reels`, `facebook.get.post`
- Transcripts: `facebook.videos.transcript.get`
