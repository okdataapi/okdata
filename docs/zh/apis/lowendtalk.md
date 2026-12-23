# LowEndTalk API

> 低价服务器和主机优惠论坛：某个分类的讨论和全站最近活跃的讨论（带主楼开头约 300 字），以及单个讨论的回复。

网页版：https://okdata.online/zh/apis/lowendtalk/

3 个接口，每次 $0.0025。地区：海外。不需要LowEndTalk账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [LowEndTalk 分类讨论](https://okdata.online/zh/apis/lowendtalk/categories/posts/list/) | `lowendtalk.list.category_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [LowEndTalk 最新讨论](https://okdata.online/zh/apis/lowendtalk/posts/list/) | `lowendtalk.list.latest_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [LowEndTalk 讨论回复](https://okdata.online/zh/apis/lowendtalk/posts/comments/list/) | `lowendtalk.list.post_comments` | Comment[] | $0.0025/次 · 每页约 30 条评论 |

## 适合做什么

- 竞品监控: `lowendtalk.list.category_posts`, `lowendtalk.list.latest_posts`, `lowendtalk.list.post_comments`
- 选品定价: `lowendtalk.list.category_posts`
- 热点研究: `lowendtalk.list.latest_posts`
- 口碑分析: `lowendtalk.list.post_comments`
