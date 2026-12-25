# 苹果应用商店 API

> 各国家/地区 App Store 里的应用：应用搜索、价格、评分、版本、开发者，用户最新写下的评论、版本历史和隐私标签，以及商店的搜索联想词。

网页版：https://okdata.online/zh/apis/app_store/

6 个接口，每次 $0.0025 到 $0.06。地区：海外。不需要苹果应用商店账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [App Store 应用详情](https://okdata.online/zh/apis/app_store/apps/get/) | `app_store.apps.get` | Product | $0.0025/次 |
| [App Store 用户评论](https://okdata.online/zh/apis/app_store/apps/reviews/list/) | `app_store.apps.reviews.list` | Review[] | $0.0025/次 · 每页约 50 条评价 |
| [App Store 应用搜索](https://okdata.online/zh/apis/app_store/apps/search/) | `app_store.search.apps` | Product[] | $0.0025/次 · 每页约 20 个商品 |
| [App Store 搜索联想词](https://okdata.online/zh/apis/app_store/suggestions/list/) | `app_store.list.search_suggestions` | Trend[] | $0.016/次 · 每页约 10 条榜单 |
| [App Store 版本历史](https://okdata.online/zh/apis/app_store/apps/versions/list/) | `app_store.list.app_versions` | Post[] | $0.06/次 · 每页约 25 条帖子 |
| [App Store 隐私标签](https://okdata.online/zh/apis/app_store/apps/privacy/get/) | `app_store.get.app_privacy` | Product | $0.035/次 |

## 适合做什么

- 选品定价: `app_store.apps.get`, `app_store.apps.reviews.list`, `app_store.search.apps`, `app_store.list.search_suggestions`, `app_store.list.app_versions`, `app_store.get.app_privacy`
- 竞品监控: `app_store.apps.get`, `app_store.search.apps`, `app_store.list.app_versions`, `app_store.get.app_privacy`
- 口碑分析: `app_store.apps.reviews.list`
- 热点研究: `app_store.list.search_suggestions`
