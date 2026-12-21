# 易车 API

> 汽车资讯和视频平台：文章和视频详情、账号搜索和账号的作品列表。

网页版：https://okdata.online/zh/apis/yiche/

5 个接口，每次 $0.028 到 $0.15。地区：中国大陆。不需要易车账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [易车文章详情](https://okdata.online/zh/apis/yiche/articles/get/) | `yiche.articles.get` | Post | $0.028/次 |
| [易车视频详情](https://okdata.online/zh/apis/yiche/videos/get/) | `yiche.videos.get` | Post | $0.028/次 |
| [易车作品搜索](https://okdata.online/zh/apis/yiche/posts/search/) | `yiche.posts.search` | Post[] | $0.15/次 · 每页约 5 条帖子 |
| [易车账号搜索](https://okdata.online/zh/apis/yiche/users/search/) | `yiche.users.search` | Account[] | $0.028/次 · 每页约 20 个账号 |
| [易车账号作品列表](https://okdata.online/zh/apis/yiche/users/posts/list/) | `yiche.users.posts.list` | Post[] | $0.028/次 · 每页约 10 条帖子 |

## 适合做什么

- 内容调研: `yiche.articles.get`, `yiche.videos.get`, `yiche.posts.search`
- 口碑分析: `yiche.posts.search`
- 竞品监控: `yiche.posts.search`, `yiche.users.posts.list`
- 找博主: `yiche.users.search`
