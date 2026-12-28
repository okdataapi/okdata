# 百度贴吧 API

> 国内老牌兴趣社区，一个话题一个吧：某个吧的帖子，可按最新回复、最新发帖或只看精品帖，带首楼开头文字、图片、发帖人、回复数和点赞数。

网页版：https://okdata.online/zh/apis/tieba/

3 个接口，每次 $0.035 到 $0.095。地区：中国大陆。不需要百度贴吧账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [百度贴吧吧内帖子](https://okdata.online/zh/apis/tieba/forums/posts/list/) | `tieba.list.forum_posts` | Post[] | $0.095/次 · 每页约 30 条帖子 |
| [百度贴吧帖子搜索](https://okdata.online/zh/apis/tieba/posts/search/) | `tieba.search.posts` | Post[] | $0.06/次 · 每页约 20 条帖子 |
| [百度贴吧帖子楼层](https://okdata.online/zh/apis/tieba/posts/comments/list/) | `tieba.list.post_comments` | Comment[] | $0.035/次 · 每页约 20 条评论 |

## 适合做什么

- 内容调研: `tieba.list.forum_posts`, `tieba.search.posts`, `tieba.list.post_comments`
- 口碑分析: `tieba.list.forum_posts`, `tieba.search.posts`, `tieba.list.post_comments`
