# Tumblr API

> 博客平台（汤博乐）：标签下的帖子、帖子搜索和某个博客的帖子，带帖子类型、热度（点赞加转发）和标签。

网页版：https://okdata.online/zh/apis/tumblr/

3 个接口，每次 $0.028 到 $0.075。地区：海外。不需要Tumblr账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Tumblr 标签帖子](https://okdata.online/zh/apis/tumblr/tags/posts/list/) | `tumblr.list.tag_posts` | Post[] | $0.028/次 · 每页约 20 条帖子 |
| [Tumblr 帖子搜索](https://okdata.online/zh/apis/tumblr/posts/search/) | `tumblr.search.posts` | Post[] | $0.075/次 · 每页约 20 条帖子 |
| [Tumblr 博客帖子](https://okdata.online/zh/apis/tumblr/blogs/posts/list/) | `tumblr.list.blog_posts` | Post[] | $0.028/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `tumblr.list.tag_posts`, `tumblr.search.posts`, `tumblr.list.blog_posts`
- 热点研究: `tumblr.list.tag_posts`
- 口碑分析: `tumblr.search.posts`
- 竞品监控: `tumblr.list.blog_posts`
