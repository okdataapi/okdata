# PTT API

> Taiwan's biggest forum: the busiest boards and the board directory, a board's latest posts, search within a board, a post's full text with its pushes and boos, and its comments.

Canonical page: https://okdata.online/apis/ptt/

6 endpoints, $0.0025 to $0.028 per call. Region: Global. No PTT login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [PTT hot boards](https://okdata.online/apis/ptt/boards/trending/) | `ptt.trending.boards` | Community[] | $0.007 per call · about 128 results per page |
| [PTT board directory](https://okdata.online/apis/ptt/boards/list/) | `ptt.list.boards` | Community[] | $0.007 per call · about 40 results per page |
| [PTT board posts](https://okdata.online/apis/ptt/boards/posts/list/) | `ptt.list.board_posts` | Post[] | $0.028 per call · about 20 posts per page |
| [PTT search within a board](https://okdata.online/apis/ptt/posts/search/) | `ptt.search.posts` | Post[] | $0.028 per call · about 20 posts per page |
| [PTT post details](https://okdata.online/apis/ptt/posts/get/) | `ptt.get.post` | Post | $0.0025 per call |
| [PTT post comments](https://okdata.online/apis/ptt/posts/comments/list/) | `ptt.list.post_comments` | Comment[] | $0.0025 per call · about 50 comments per page |

## Good for

- Trend research: `ptt.trending.boards`, `ptt.list.board_posts`
- Content research: `ptt.trending.boards`, `ptt.list.boards`, `ptt.list.board_posts`, `ptt.search.posts`, `ptt.get.post`, `ptt.list.post_comments`
- Word of mouth: `ptt.list.board_posts`, `ptt.search.posts`, `ptt.get.post`, `ptt.list.post_comments`
