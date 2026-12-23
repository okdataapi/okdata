# Truth Social API

> 特朗普创办的社交平台：按链接取帖子，知名账号的资料、帖子和回复，以及此刻的热门帖子。

网页版：https://okdata.online/zh/apis/truthsocial/

5 个接口，每次 $0.0035。地区：海外。不需要Truth Social账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Truth Social 帖子](https://okdata.online/zh/apis/truthsocial/posts/get/) | `truthsocial.get.post` | Post | $0.0035/次 |
| [Truth Social 账号资料](https://okdata.online/zh/apis/truthsocial/users/get/) | `truthsocial.get.user` | Account | $0.0035/次 |
| [Truth Social 账号发帖](https://okdata.online/zh/apis/truthsocial/users/posts/list/) | `truthsocial.list.user_posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Truth Social 账号回复](https://okdata.online/zh/apis/truthsocial/users/replies/list/) | `truthsocial.list.user_replies` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Truth Social 热门帖子](https://okdata.online/zh/apis/truthsocial/posts/trending/) | `truthsocial.trending.posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |

## 适合做什么

- 内容调研: `truthsocial.get.post`, `truthsocial.list.user_posts`, `truthsocial.list.user_replies`, `truthsocial.trending.posts`
- 竞品监控: `truthsocial.get.post`, `truthsocial.get.user`, `truthsocial.list.user_posts`, `truthsocial.list.user_replies`
- 找博主: `truthsocial.get.user`
- 热点研究: `truthsocial.trending.posts`
