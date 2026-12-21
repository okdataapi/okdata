# V2EX API

> 国内程序员和创作者社区：全站最新主题和节点下的主题，带正文和回复数。

网页版：https://okdata.online/zh/apis/v2ex/

2 个接口，每次 $0.016 到 $0.075。地区：中国大陆。不需要V2EX账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [V2EX 全站最新主题](https://okdata.online/zh/apis/v2ex/topics/list/) | `v2ex.list.topics` | Post[] | $0.075/次 · 每页约 40 条帖子 |
| [V2EX 节点主题](https://okdata.online/zh/apis/v2ex/nodes/topics/list/) | `v2ex.list.node_topics` | Post[] | $0.016/次 · 每页约 10 条帖子 |

## 适合做什么

- 热点研究: `v2ex.list.topics`
- 口碑分析: `v2ex.list.topics`, `v2ex.list.node_topics`
- 内容调研: `v2ex.list.node_topics`
