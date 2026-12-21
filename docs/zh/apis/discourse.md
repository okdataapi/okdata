# Discourse 论坛 API

> 四个基于 Discourse 的 AI 开发者论坛（Hugging Face、OpenAI、PyTorch 和 Cursor）：最新主题、全文搜帖和主题下的楼层。

网页版：https://okdata.online/zh/apis/discourse/

3 个接口，每次 $0.007 到 $0.022。地区：海外。不需要Discourse 论坛账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Discourse 论坛最新主题](https://okdata.online/zh/apis/discourse/topics/list/) | `discourse.list.topics` | Post[] | $0.022/次 · 每页约 30 条帖子 |
| [Discourse 论坛搜帖](https://okdata.online/zh/apis/discourse/posts/search/) | `discourse.search.posts` | Post[] | $0.022/次 · 每页约 50 条帖子 |
| [Discourse 论坛主题楼层](https://okdata.online/zh/apis/discourse/topics/posts/list/) | `discourse.list.topic_posts` | Comment[] | $0.007/次 · 每页约 20 条评论 |

## 适合做什么

- 口碑分析: `discourse.list.topics`, `discourse.search.posts`, `discourse.list.topic_posts`
- 热点研究: `discourse.list.topics`
- 竞品监控: `discourse.search.posts`
