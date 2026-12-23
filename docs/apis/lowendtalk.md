# LowEndTalk API

> The forum for low-cost servers and hosting deals: a category's discussions and the most recently active across the forum, each with the start of its opening post, and a discussion's replies.

Canonical page: https://okdata.online/apis/lowendtalk/

3 endpoints, $0.0025 per call. Region: Global. No LowEndTalk login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [LowEndTalk category discussions](https://okdata.online/apis/lowendtalk/categories/posts/list/) | `lowendtalk.list.category_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [LowEndTalk latest discussions](https://okdata.online/apis/lowendtalk/posts/list/) | `lowendtalk.list.latest_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [LowEndTalk discussion replies](https://okdata.online/apis/lowendtalk/posts/comments/list/) | `lowendtalk.list.post_comments` | Comment[] | $0.0025 per call · about 30 comments per page |

## Good for

- Competitor monitoring: `lowendtalk.list.category_posts`, `lowendtalk.list.latest_posts`, `lowendtalk.list.post_comments`
- Product research: `lowendtalk.list.category_posts`
- Trend research: `lowendtalk.list.latest_posts`
- Word of mouth: `lowendtalk.list.post_comments`
