# 微信公众号 API

> 公众号文章和历史文章，不用扫码。

网页版：https://okdata.online/zh/apis/wechat_mp/

14 个接口，每次 $0.02 到 $0.15。地区：中国大陆。不需要微信公众号账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) | `wechat_mp.accounts.search` | Account[] | $0.058/条 · 每次最多 $0.58 |
| [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) | `wechat_mp.accounts.articles.list` | Post[] | $0.02/次 · 每页约 10 篇文章 |
| [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) | `wechat_mp.articles.get` | Post | $0.02/次 |
| [公众号资料](https://okdata.online/zh/apis/wechat_mp/accounts/get/) | `wechat_mp.accounts.get` | Account | $0.02/次 |
| [公众号文章评论](https://okdata.online/zh/apis/wechat_mp/articles/comments/list/) | `wechat_mp.articles.comments.list` | Comment[] | $0.03/次 · 每页约 20 条评论 |
| [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) | `wechat_mp.articles.metrics` | Post | $0.03/次 |
| [公众号评论回复](https://okdata.online/zh/apis/wechat_mp/comments/replies/list/) | `wechat_mp.comments.replies.list` | Comment[] | $0.03/次 · 每页约 3 条评论 |
| [公众号主体信息](https://okdata.online/zh/apis/wechat_mp/accounts/owner/get/) | `wechat_mp.accounts.owner.get` | AccountOwner | $0.15/次 |
| [互选公众号达人搜索](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/search/) | `wechat_mp.huxuan.creators.search` | Creator[] | $0.143/次 · 每页约 30 位达人 |
| [互选公众号达人详情](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/get/) | `wechat_mp.huxuan.creators.get` | Creator | $0.086/次 |
| [互选公众号文章](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/articles/list/) | `wechat_mp.huxuan.creators.articles.list` | Post[] | $0.143/次 · 每页约 20 篇文章 |
| [互选公众号文章详情](https://okdata.online/zh/apis/wechat_mp/huxuan/articles/get/) | `wechat_mp.huxuan.articles.get` | Post | $0.086/次 |
| [公众号文章详情（含阅读数）](https://okdata.online/zh/apis/wechat_mp/articles/full/get/) | `wechat_mp.articles.full.get` | Post | $0.058/次 |
| [公众号热门文章榜](https://okdata.online/zh/apis/wechat_mp/articles/trending/) | `wechat_mp.articles.trending` | Post[] | $0.058/次 · 每页约 50 篇文章 |

## 适合做什么

- 竞品监控: `wechat_mp.accounts.search`, `wechat_mp.accounts.articles.list`, `wechat_mp.accounts.get`, `wechat_mp.articles.metrics`, `wechat_mp.accounts.owner.get`, `wechat_mp.articles.full.get`
- 内容调研: `wechat_mp.accounts.articles.list`, `wechat_mp.articles.get`, `wechat_mp.articles.metrics`, `wechat_mp.huxuan.creators.articles.list`, `wechat_mp.huxuan.articles.get`, `wechat_mp.articles.full.get`, `wechat_mp.articles.trending`
- 口碑分析: `wechat_mp.articles.comments.list`, `wechat_mp.comments.replies.list`
- 找博主: `wechat_mp.huxuan.creators.search`, `wechat_mp.huxuan.creators.get`, `wechat_mp.huxuan.creators.articles.list`
- 热点研究: `wechat_mp.articles.trending`
