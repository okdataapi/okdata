# Lemmy API

> 分布在多个服务器上的联邦式链接聚合社区：某个社区的帖子、某个服务器的首页、帖子搜索和社区里的评论，带赞、踩和净分。

网页版：https://okdata.online/zh/apis/lemmy/

4 个接口，每次 $0.0035。地区：海外。不需要Lemmy账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Lemmy 社区帖子](https://okdata.online/zh/apis/lemmy/communities/posts/list/) | `lemmy.list.community_posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Lemmy 首页帖子](https://okdata.online/zh/apis/lemmy/posts/list/) | `lemmy.list.feed_posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Lemmy 帖子搜索](https://okdata.online/zh/apis/lemmy/posts/search/) | `lemmy.search.posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Lemmy 社区评论](https://okdata.online/zh/apis/lemmy/communities/comments/list/) | `lemmy.list.community_comments` | Comment[] | $0.0035/次 · 每页约 10 条评论 |

## 适合做什么

- 内容调研: `lemmy.list.community_posts`, `lemmy.list.feed_posts`, `lemmy.search.posts`
- 口碑分析: `lemmy.list.community_posts`, `lemmy.search.posts`, `lemmy.list.community_comments`
- 热点研究: `lemmy.list.feed_posts`
