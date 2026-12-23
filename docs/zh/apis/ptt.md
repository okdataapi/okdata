# PTT 批踢踢 API

> 台湾最大的论坛：热门看板和看板目录、看板最新帖子、看板内搜索、帖子全文及推嘘数，以及帖子的推文。

网页版：https://okdata.online/zh/apis/ptt/

6 个接口，每次 $0.0025 到 $0.028。地区：海外。不需要PTT 批踢踢账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [PTT 热门看板](https://okdata.online/zh/apis/ptt/boards/trending/) | `ptt.trending.boards` | Community[] | $0.007/次 · 每页约 128 条结果 |
| [PTT 看板目录](https://okdata.online/zh/apis/ptt/boards/list/) | `ptt.list.boards` | Community[] | $0.007/次 · 每页约 40 条结果 |
| [PTT 看板帖子](https://okdata.online/zh/apis/ptt/boards/posts/list/) | `ptt.list.board_posts` | Post[] | $0.028/次 · 每页约 20 条帖子 |
| [PTT 看板内搜索](https://okdata.online/zh/apis/ptt/posts/search/) | `ptt.search.posts` | Post[] | $0.028/次 · 每页约 20 条帖子 |
| [PTT 帖子详情](https://okdata.online/zh/apis/ptt/posts/get/) | `ptt.get.post` | Post | $0.0025/次 |
| [PTT 帖子推文](https://okdata.online/zh/apis/ptt/posts/comments/list/) | `ptt.list.post_comments` | Comment[] | $0.0025/次 · 每页约 50 条评论 |

## 适合做什么

- 热点研究: `ptt.trending.boards`, `ptt.list.board_posts`
- 内容调研: `ptt.trending.boards`, `ptt.list.boards`, `ptt.list.board_posts`, `ptt.search.posts`, `ptt.get.post`, `ptt.list.post_comments`
- 口碑分析: `ptt.list.board_posts`, `ptt.search.posts`, `ptt.get.post`, `ptt.list.post_comments`
