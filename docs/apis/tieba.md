# Baidu Tieba API

> China's long-running forum network, one forum (吧) per topic: a forum's threads by latest reply, newest or featured, with the start of each opening post, pictures, poster, replies and likes.

Canonical page: https://okdata.online/apis/tieba/

3 endpoints, $0.035 to $0.095 per call. Region: Mainland China. No Baidu Tieba login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Baidu Tieba forum threads](https://okdata.online/apis/tieba/forums/posts/list/) | `tieba.list.forum_posts` | Post[] | $0.095 per call · about 30 posts per page |
| [Baidu Tieba post search](https://okdata.online/apis/tieba/posts/search/) | `tieba.search.posts` | Post[] | $0.06 per call · about 20 posts per page |
| [Baidu Tieba post floors](https://okdata.online/apis/tieba/posts/comments/list/) | `tieba.list.post_comments` | Comment[] | $0.035 per call · about 20 comments per page |

## Good for

- Content research: `tieba.list.forum_posts`, `tieba.search.posts`, `tieba.list.post_comments`
- Word of mouth: `tieba.list.forum_posts`, `tieba.search.posts`, `tieba.list.post_comments`
