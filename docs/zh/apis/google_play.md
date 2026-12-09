# Google Play API

> 各国家/地区 Google Play 里的安卓应用：应用搜索、带安装量和各星级分布的应用详情，以及用户评论。

网页版：https://okdata.online/zh/apis/google_play/

3 个接口，每次 $0.003。地区：海外。不需要Google Play账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Google Play 应用搜索](https://okdata.online/zh/apis/google_play/apps/search/) | `google_play.apps.search` | Product[] | $0.003/次 · 每页约 20 个商品 |
| [Google Play 应用详情](https://okdata.online/zh/apis/google_play/apps/get/) | `google_play.apps.get` | Product | $0.003/次 |
| [Google Play 用户评论](https://okdata.online/zh/apis/google_play/apps/reviews/list/) | `google_play.apps.reviews.list` | Review[] | $0.003/次 · 每页约 40 条评价 |

## 适合做什么

- 选品定价: `google_play.apps.search`, `google_play.apps.get`, `google_play.apps.reviews.list`
- 竞品监控: `google_play.apps.search`, `google_play.apps.get`
- 口碑分析: `google_play.apps.reviews.list`
