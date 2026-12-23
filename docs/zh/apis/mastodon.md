# Mastodon API

> 联邦式微博网络（长毛象）：某个服务器的公开时间线、热门嘟文和某个账号的嘟文，带点赞、转嘟、回复数、语言和话题标签。不提供关注和粉丝列表。

网页版：https://okdata.online/zh/apis/mastodon/

3 个接口，每次 $0.0035。地区：海外。不需要Mastodon账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Mastodon 服务器时间线](https://okdata.online/zh/apis/mastodon/timeline/list/) | `mastodon.list.timeline_posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Mastodon 热门嘟文](https://okdata.online/zh/apis/mastodon/posts/trending/) | `mastodon.trending.posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Mastodon 账号的嘟文](https://okdata.online/zh/apis/mastodon/users/posts/list/) | `mastodon.list.user_posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `mastodon.list.timeline_posts`, `mastodon.trending.posts`, `mastodon.list.user_posts`
- 热点研究: `mastodon.list.timeline_posts`, `mastodon.trending.posts`
- 竞品监控: `mastodon.list.user_posts`
