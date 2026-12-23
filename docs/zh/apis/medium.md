# Medium API

> 英文博客写作平台：某个标签、某位作者或某个专栏下的最新文章。

网页版：https://okdata.online/zh/apis/medium/

7 个接口，每次 $0.0035 到 $0.06。地区：海外。不需要Medium账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Medium 标签文章](https://okdata.online/zh/apis/medium/tags/posts/list/) | `medium.tags.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Medium 作者文章](https://okdata.online/zh/apis/medium/users/posts/list/) | `medium.users.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Medium 专栏文章](https://okdata.online/zh/apis/medium/publications/posts/list/) | `medium.publications.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Medium 专栏资料](https://okdata.online/zh/apis/medium/publications/get/) | `medium.get.publication` | Account | $0.012/次 |
| [Medium 专栏搜索](https://okdata.online/zh/apis/medium/publications/search/) | `medium.search.publications` | Account[] | $0.06/次 · 每页约 10 个账号 |
| [Medium 文章](https://okdata.online/zh/apis/medium/posts/get/) | `medium.get.post` | Post | $0.0035/次 |
| [Medium 文章搜索](https://okdata.online/zh/apis/medium/posts/search/) | `medium.search.posts` | Post[] | $0.035/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `medium.tags.posts.list`, `medium.users.posts.list`, `medium.publications.posts.list`, `medium.get.publication`, `medium.search.publications`, `medium.get.post`, `medium.search.posts`
- 热点研究: `medium.tags.posts.list`, `medium.search.posts`
- 找博主: `medium.users.posts.list`, `medium.search.publications`
- 竞品监控: `medium.publications.posts.list`, `medium.get.publication`
