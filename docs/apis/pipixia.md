# Pipixia (皮皮虾) API

> ByteDance's meme and funny-video app: post search, posts, their famous comments and the hot boards.

Canonical page: https://okdata.online/apis/pipixia/

10 endpoints, $0.0025 per call. Region: Mainland China. No Pipixia (皮皮虾) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Pipixia post search](https://okdata.online/apis/pipixia/posts/search/) | `pipixia.posts.search` | Post[] | $0.0025 per call · about 18 posts per page |
| [Pipixia post details](https://okdata.online/apis/pipixia/posts/get/) | `pipixia.posts.get` | Post | $0.0025 per call |
| [Pipixia post comments](https://okdata.online/apis/pipixia/posts/comments/list/) | `pipixia.posts.comments.list` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Pipixia hot boards](https://okdata.online/apis/pipixia/posts/trending/) | `pipixia.posts.trending` | Post[] | $0.0025 per call · about 20 posts per page |
| [Pipixia home feed](https://okdata.online/apis/pipixia/home/posts/list/) | `pipixia.list.home_posts` | Post[] | $0.0025 per call · about 12 posts per page |
| [Pipixia hot searches](https://okdata.online/apis/pipixia/trends/list/) | `pipixia.list.trends` | Trend[] | $0.0025 per call · about 10 board entries per page |
| [A Pipixia hashtag](https://okdata.online/apis/pipixia/hashtags/get/) | `pipixia.get.hashtag` | Topic | $0.0025 per call |
| [Posts under a Pipixia hashtag](https://okdata.online/apis/pipixia/hashtags/posts/list/) | `pipixia.list.hashtag_posts` | Post[] | $0.0025 per call · about 12 posts per page |
| [Pipixia creator profile](https://okdata.online/apis/pipixia/users/get/) | `pipixia.get.user` | Account | $0.0025 per call |
| [A Pipixia creator's posts](https://okdata.online/apis/pipixia/users/posts/list/) | `pipixia.list.user_posts` | Post[] | $0.0025 per call · about 20 posts per page |

## Good for

- Content research: `pipixia.posts.search`, `pipixia.posts.get`, `pipixia.posts.comments.list`, `pipixia.posts.trending`, `pipixia.list.home_posts`, `pipixia.list.hashtag_posts`, `pipixia.list.user_posts`
- Word of mouth: `pipixia.posts.comments.list`
- Trend research: `pipixia.posts.trending`, `pipixia.list.home_posts`, `pipixia.list.trends`, `pipixia.get.hashtag`, `pipixia.list.hashtag_posts`
- Creator discovery: `pipixia.get.user`, `pipixia.list.user_posts`
