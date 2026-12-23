# NodeSeek API

> The Chinese-language forum for servers and VPS deals: a category's posts, the newest posts across the forum, one post's full text with views and likes, and its replies in floor order.

Canonical page: https://okdata.online/apis/nodeseek/

4 endpoints, $0.0025 per call. Region: Mainland China. No NodeSeek login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [NodeSeek category posts](https://okdata.online/apis/nodeseek/categories/posts/list/) | `nodeseek.list.category_posts` | Post[] | $0.0025 per call · about 100 posts per page |
| [NodeSeek latest posts](https://okdata.online/apis/nodeseek/posts/list/) | `nodeseek.list.latest_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [NodeSeek post](https://okdata.online/apis/nodeseek/posts/get/) | `nodeseek.get.post` | Post | $0.0025 per call |
| [NodeSeek post replies](https://okdata.online/apis/nodeseek/posts/comments/list/) | `nodeseek.list.post_comments` | Comment[] | $0.0025 per call · about 10 comments per page |

## Good for

- Competitor monitoring: `nodeseek.list.category_posts`, `nodeseek.list.latest_posts`, `nodeseek.get.post`, `nodeseek.list.post_comments`
- Trend research: `nodeseek.list.category_posts`, `nodeseek.list.latest_posts`
- Content research: `nodeseek.get.post`
- Word of mouth: `nodeseek.list.post_comments`
