# Facebook API

> Public posts by keyword, a page's posts, and the comments and replies under a post.

Canonical page: https://okdata.online/apis/facebook/

6 endpoints, $0.004 to $0.058 per call. Region: Global. No Facebook login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Facebook post search](https://okdata.online/apis/facebook/posts/search/) | `facebook.posts.search` | Post[] | $0.058 per call · about 10 posts per page |
| [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/) | `facebook.pages.get` | Account | $0.058 per call |
| [Facebook page posts](https://okdata.online/apis/facebook/pages/posts/list/) | `facebook.pages.posts.list` | Post[] | $0.058 per call · about 3 posts per page |
| [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/) | `facebook.posts.comments.list` | Comment[] | $0.058 per call · about 10 comments per page |
| [Facebook comment replies](https://okdata.online/apis/facebook/comments/replies/list/) | `facebook.comments.replies.list` | Comment[] | $0.058 per call · about 10 comments per page |
| [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/) | `facebook.videos.transcript.get` | Transcript | $0.004 per call |

## Good for

- Content research: `facebook.posts.search`, `facebook.pages.posts.list`, `facebook.videos.transcript.get`
- Word of mouth: `facebook.posts.search`, `facebook.posts.comments.list`, `facebook.comments.replies.list`
- Competitor monitoring: `facebook.pages.get`, `facebook.pages.posts.list`
- Transcripts: `facebook.videos.transcript.get`
