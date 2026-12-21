# 虎扑 API

> 国内体育和男性生活社区：板块帖子、帖子详情（浏览和推荐数）和回复（亮数）。

网页版：https://okdata.online/zh/apis/hupu/

3 个接口，每次 $0.035 到 $0.06。地区：中国大陆。不需要虎扑账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [虎扑板块帖子](https://okdata.online/zh/apis/hupu/boards/threads/list/) | `hupu.list.board_threads` | Post[] | $0.06/次 · 每页约 50 条帖子 |
| [虎扑帖子详情](https://okdata.online/zh/apis/hupu/threads/get/) | `hupu.get.thread` | Post | $0.035/次 |
| [虎扑帖子回复](https://okdata.online/zh/apis/hupu/threads/replies/list/) | `hupu.list.thread_replies` | Comment[] | $0.06/次 · 每页约 20 条评论 |

## 适合做什么

- 热点研究: `hupu.list.board_threads`
- 口碑分析: `hupu.list.board_threads`, `hupu.get.thread`, `hupu.list.thread_replies`
- 内容调研: `hupu.get.thread`
