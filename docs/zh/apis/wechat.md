# 微信搜一搜 API

> 微信搜一搜：公众号文章、视频号视频和小程序。

网页版：https://okdata.online/zh/apis/wechat/

5 个接口，每次 $0.022 到 $0.19。地区：中国大陆。不需要微信搜一搜账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [微信搜一搜综合搜索](https://okdata.online/zh/apis/wechat/posts/search/) | `wechat.search.posts` | Post[] | $0.095/次 · 每页约 20 条帖子 |
| [微信公众号实时查找](https://okdata.online/zh/apis/wechat/accounts/search/) | `wechat.search.accounts` | Account[] | $0.022/次 · 每页约 12 个账号 |
| [微信指数](https://okdata.online/zh/apis/wechat/index/keywords/history/) | `wechat.history.index_keyword` | KeywordHistory[] | $0.19/次 · 每页约 1 条结果 |
| [微信搜一搜推荐词](https://okdata.online/zh/apis/wechat/keywords/related/) | `wechat.related.keywords` | KeywordRelated[] | $0.19/次 · 每页约 9 条结果 |
| [微信小程序搜索](https://okdata.online/zh/apis/wechat/miniprograms/search/) | `wechat.search.miniprograms` | Miniprogram[] | $0.19/次 · 每页约 25 条结果 |

## 适合做什么

- 内容调研: `wechat.search.posts`, `wechat.related.keywords`
- 热点研究: `wechat.search.posts`, `wechat.history.index_keyword`, `wechat.related.keywords`
- 口碑分析: `wechat.search.posts`
- 竞品监控: `wechat.search.accounts`, `wechat.search.miniprograms`
- 找博主: `wechat.search.accounts`
- 选品定价: `wechat.search.miniprograms`
