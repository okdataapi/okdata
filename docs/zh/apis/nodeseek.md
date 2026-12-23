# NodeSeek API

> 中文服务器与 VPS 论坛：某个板块的帖子、全站最新帖子、单个帖子的全文（带浏览量和点赞数），以及按楼层排列的回复。

网页版：https://okdata.online/zh/apis/nodeseek/

4 个接口，每次 $0.0025。地区：中国大陆。不需要NodeSeek账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [NodeSeek 板块帖子](https://okdata.online/zh/apis/nodeseek/categories/posts/list/) | `nodeseek.list.category_posts` | Post[] | $0.0025/次 · 每页约 100 条帖子 |
| [NodeSeek 最新帖子](https://okdata.online/zh/apis/nodeseek/posts/list/) | `nodeseek.list.latest_posts` | Post[] | $0.0025/次 · 每页约 20 条帖子 |
| [NodeSeek 帖子详情](https://okdata.online/zh/apis/nodeseek/posts/get/) | `nodeseek.get.post` | Post | $0.0025/次 |
| [NodeSeek 帖子回复](https://okdata.online/zh/apis/nodeseek/posts/comments/list/) | `nodeseek.list.post_comments` | Comment[] | $0.0025/次 · 每页约 10 条评论 |

## 适合做什么

- 竞品监控: `nodeseek.list.category_posts`, `nodeseek.list.latest_posts`, `nodeseek.get.post`, `nodeseek.list.post_comments`
- 热点研究: `nodeseek.list.category_posts`, `nodeseek.list.latest_posts`
- 内容调研: `nodeseek.get.post`
- 口碑分析: `nodeseek.list.post_comments`
