# Medium API

> 英文博客写作平台：某个标签、某位作者或某个专栏下的最新文章。

网页版：https://okdata.online/zh/apis/medium/

3 个接口，每次 $0.0035。地区：海外。不需要Medium账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Medium 标签文章](https://okdata.online/zh/apis/medium/tags/posts/list/) | `medium.tags.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Medium 作者文章](https://okdata.online/zh/apis/medium/users/posts/list/) | `medium.users.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Medium 专栏文章](https://okdata.online/zh/apis/medium/publications/posts/list/) | `medium.publications.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `medium.tags.posts.list`, `medium.users.posts.list`, `medium.publications.posts.list`
- 热点研究: `medium.tags.posts.list`
- 找博主: `medium.users.posts.list`
- 竞品监控: `medium.publications.posts.list`
