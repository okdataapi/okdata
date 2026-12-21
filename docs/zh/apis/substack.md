# Substack API

> 付费和免费通讯（newsletter）平台：全站文章搜索、通讯搜索和资料（含订阅人数）、最新文章，以及带点赞、评论和转发的文章详情。

网页版：https://okdata.online/zh/apis/substack/

5 个接口，每次 $0.0035 到 $0.005。地区：海外。不需要Substack账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Substack 通讯搜索](https://okdata.online/zh/apis/substack/publications/search/) | `substack.publications.search` | Account[] | $0.0035/次 · 每页约 10 个账号 |
| [Substack 通讯资料](https://okdata.online/zh/apis/substack/publications/get/) | `substack.publications.get` | Account | $0.0035/次 |
| [Substack 通讯文章](https://okdata.online/zh/apis/substack/publications/posts/list/) | `substack.publications.posts.list` | Post[] | $0.0035/次 · 每页约 10 条帖子 |
| [Substack 文章详情](https://okdata.online/zh/apis/substack/posts/get/) | `substack.posts.get` | Post | $0.0035/次 |
| [Substack 全站文章搜索](https://okdata.online/zh/apis/substack/posts/search/) | `substack.search.posts` | Post[] | $0.005/次 · 每页约 12 条帖子 |

## 适合做什么

- 找博主: `substack.publications.search`, `substack.publications.get`
- 内容调研: `substack.publications.search`, `substack.publications.posts.list`, `substack.posts.get`, `substack.search.posts`
- 竞品监控: `substack.publications.get`, `substack.publications.posts.list`, `substack.search.posts`
