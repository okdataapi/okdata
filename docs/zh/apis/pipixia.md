# 皮皮虾 API

> 字节跳动旗下的搞笑短视频社区：作品搜索、作品详情、神评论和热榜。

网页版：https://okdata.online/zh/apis/pipixia/

10 个接口，每次 $0.0025。地区：中国大陆。不需要皮皮虾账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [皮皮虾作品搜索](https://okdata.online/zh/apis/pipixia/posts/search/) | `pipixia.posts.search` | Post[] | $0.0025/次 · 每页约 18 条帖子 |
| [皮皮虾作品详情](https://okdata.online/zh/apis/pipixia/posts/get/) | `pipixia.posts.get` | Post | $0.0025/次 |
| [皮皮虾作品评论](https://okdata.online/zh/apis/pipixia/posts/comments/list/) | `pipixia.posts.comments.list` | Comment[] | $0.0025/次 · 每页约 20 条评论 |
| [皮皮虾热榜](https://okdata.online/zh/apis/pipixia/posts/trending/) | `pipixia.posts.trending` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [皮皮虾首页推荐](https://okdata.online/zh/apis/pipixia/home/posts/list/) | `pipixia.list.home_posts` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [皮皮虾热搜词](https://okdata.online/zh/apis/pipixia/trends/list/) | `pipixia.list.trends` | Trend[] | $0.0025/次 · 每页约 10 条榜单 |
| [皮皮虾话题详情](https://okdata.online/zh/apis/pipixia/hashtags/get/) | `pipixia.get.hashtag` | Topic | $0.0025/次 |
| [皮皮虾话题下的作品](https://okdata.online/zh/apis/pipixia/hashtags/posts/list/) | `pipixia.list.hashtag_posts` | Post[] | $0.0025/次 · 每页约 12 条帖子 |
| [皮皮虾用户资料](https://okdata.online/zh/apis/pipixia/users/get/) | `pipixia.get.user` | Account | $0.0025/次 |
| [皮皮虾用户作品](https://okdata.online/zh/apis/pipixia/users/posts/list/) | `pipixia.list.user_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `pipixia.posts.search`, `pipixia.posts.get`, `pipixia.posts.comments.list`, `pipixia.posts.trending`, `pipixia.list.home_posts`, `pipixia.list.hashtag_posts`, `pipixia.list.user_posts`
- 口碑分析: `pipixia.posts.comments.list`
- 热点研究: `pipixia.posts.trending`, `pipixia.list.home_posts`, `pipixia.list.trends`, `pipixia.get.hashtag`, `pipixia.list.hashtag_posts`
- 找博主: `pipixia.get.user`, `pipixia.list.user_posts`
