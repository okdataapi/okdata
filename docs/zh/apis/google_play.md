# Google Play API

> 各国家/地区 Google Play 里的安卓应用：应用搜索和搜索联想词、带安装量和各星级分布的应用详情，以及用户评论。

网页版：https://okdata.online/zh/apis/google_play/

13 个接口，每次 $0.0035 到 $0.035。地区：海外。不需要Google Play账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Google Play 应用搜索](https://okdata.online/zh/apis/google_play/apps/search/) | `google_play.apps.search` | Product[] | $0.0035/次 · 每页约 20 个商品 |
| [Google Play 应用详情](https://okdata.online/zh/apis/google_play/apps/get/) | `google_play.apps.get` | Product | $0.0035/次 |
| [Google Play 用户评论](https://okdata.online/zh/apis/google_play/apps/reviews/list/) | `google_play.apps.reviews.list` | Review[] | $0.0035/次 · 每页约 40 条评价 |
| [Google Play 热门榜](https://okdata.online/zh/apis/google_play/charts/apps/list/) | `google_play.list.chart_apps` | Product[] | $0.007/次 · 每页约 200 个商品 |
| [Google Play 相似应用](https://okdata.online/zh/apis/google_play/apps/related/) | `google_play.related.apps` | Product[] | $0.007/次 · 每页约 50 个商品 |
| [Google Play 开发者的应用](https://okdata.online/zh/apis/google_play/developers/apps/list/) | `google_play.list.developer_apps` | Product[] | $0.005/次 · 每页约 50 个商品 |
| [Google Play 数据安全](https://okdata.online/zh/apis/google_play/apps/data_safety/get/) | `google_play.get.app_data_safety` | Product | $0.007/次 |
| [Google Play 应用权限](https://okdata.online/zh/apis/google_play/apps/permissions/get/) | `google_play.get.app_permissions` | Product | $0.007/次 |
| [Google Play 图书详情](https://okdata.online/zh/apis/google_play/books/get/) | `google_play.get.book` | Product | $0.007/次 |
| [Google Play 图书评论](https://okdata.online/zh/apis/google_play/books/reviews/list/) | `google_play.list.book_reviews` | Review[] | $0.035/次 · 每页约 1000 条评价 |
| [Google Play 图书分类](https://okdata.online/zh/apis/google_play/books/categories/list/) | `google_play.list.book_categories` | ProductCategory[] | $0.007/次 · 每页约 70 条结果 |
| [Google Play 分类图书](https://okdata.online/zh/apis/google_play/categories/books/list/) | `google_play.list.category_books` | Product[] | $0.007/次 · 每页约 100 个商品 |
| [Google Play 搜索联想词](https://okdata.online/zh/apis/google_play/suggestions/list/) | `google_play.list.search_suggestions` | Trend[] | $0.016/次 · 每页约 5 条榜单 |

## 适合做什么

- 选品定价: `google_play.apps.search`, `google_play.apps.get`, `google_play.apps.reviews.list`, `google_play.list.chart_apps`, `google_play.related.apps`, `google_play.list.developer_apps`, `google_play.get.app_data_safety`, `google_play.get.app_permissions`, `google_play.get.book`, `google_play.list.book_reviews`, `google_play.list.book_categories`, `google_play.list.category_books`, `google_play.list.search_suggestions`
- 竞品监控: `google_play.apps.search`, `google_play.apps.get`, `google_play.list.chart_apps`, `google_play.related.apps`, `google_play.list.developer_apps`, `google_play.get.app_data_safety`, `google_play.get.app_permissions`, `google_play.get.book`
- 口碑分析: `google_play.apps.reviews.list`, `google_play.list.book_reviews`
- 热点研究: `google_play.list.chart_apps`, `google_play.list.category_books`, `google_play.list.search_suggestions`
