# 微信公众号 API

> 公众号文章和历史文章，不用扫码。

网页版：https://okdata.online/zh/apis/wechat_mp/

15 个接口，每次 $0.009 到 $0.38。地区：中国大陆。不需要微信公众号账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) | `wechat_mp.search.accounts` | Account[] | $0.064/条 · 每次最多 $0.64 |
| [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) | `wechat_mp.list.account_articles` | Post[] | $0.028/次 · 每页约 10 篇文章 |
| [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) | `wechat_mp.get.article` | Post | $0.022/次 |
| [公众号资料](https://okdata.online/zh/apis/wechat_mp/accounts/get/) | `wechat_mp.get.account` | Account | $0.022/次 |
| [公众号文章评论](https://okdata.online/zh/apis/wechat_mp/articles/comments/list/) | `wechat_mp.list.article_comments` | Comment[] | $0.035/次 · 每页约 20 条评论 |
| [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) | `wechat_mp.metrics.article` | Post | $0.045/次 |
| [公众号评论回复](https://okdata.online/zh/apis/wechat_mp/comments/replies/list/) | `wechat_mp.list.comment_replies` | Comment[] | $0.035/次 · 每页约 3 条评论 |
| [公众号主体信息](https://okdata.online/zh/apis/wechat_mp/accounts/owner/get/) | `wechat_mp.get.account_owner` | AccountOwner | $0.19/次 |
| [公众号文章详情（含阅读数）](https://okdata.online/zh/apis/wechat_mp/articles/full/get/) | `wechat_mp.get.article_full` | Post | $0.075/次 |
| [公众号热门文章榜](https://okdata.online/zh/apis/wechat_mp/articles/trending/) | `wechat_mp.trending.articles` | Post[] | $0.075/次 · 每页约 50 篇文章 |
| [公众号绑定的视频号](https://okdata.online/zh/apis/wechat_mp/accounts/channel/get/) | `wechat_mp.get.account_channel` | Account | $0.38/次 |
| [公众号低粉爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/breakouts/list/) | `wechat_mp.list.breakout_articles` | Post[] | $0.075/次 · 每页约 50 条帖子 |
| [公众号10万+和原创爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/top/list/) | `wechat_mp.list.top_articles` | Post[] | $0.012/次 · 每页约 50 条帖子 |
| [公众号头条阅读增长榜](https://okdata.online/zh/apis/wechat_mp/accounts/trending/) | `wechat_mp.trending.accounts` | Account[] | $0.012/次 · 每页约 20 个账号 |
| [公众号文章库检索](https://okdata.online/zh/apis/wechat_mp/articles/search/) | `wechat_mp.search.articles` | Post[] | $0.009/次 · 每页约 20 篇文章 |

## 适合做什么

- 竞品监控: `wechat_mp.search.accounts`, `wechat_mp.list.account_articles`, `wechat_mp.get.account`, `wechat_mp.metrics.article`, `wechat_mp.get.account_owner`, `wechat_mp.get.article_full`, `wechat_mp.get.account_channel`
- 内容调研: `wechat_mp.list.account_articles`, `wechat_mp.get.article`, `wechat_mp.metrics.article`, `wechat_mp.get.article_full`, `wechat_mp.trending.articles`, `wechat_mp.list.breakout_articles`, `wechat_mp.list.top_articles`, `wechat_mp.search.articles`
- 口碑分析: `wechat_mp.list.article_comments`, `wechat_mp.list.comment_replies`
- 热点研究: `wechat_mp.trending.articles`, `wechat_mp.list.breakout_articles`, `wechat_mp.list.top_articles`, `wechat_mp.trending.accounts`, `wechat_mp.search.articles`
- 找博主: `wechat_mp.get.account_channel`, `wechat_mp.trending.accounts`
