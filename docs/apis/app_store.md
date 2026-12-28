# App Store API

> Any iPhone, iPad or Mac app in any country's store: app search, price, ratings, version and developer, its latest written reviews, version history and privacy labels, the top charts, similar apps and a developer's apps, and the searches the store suggests.

Canonical page: https://okdata.online/apis/app_store/

9 endpoints, $0.0025 to $0.06 per call. Region: Global. No App Store login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [App Store app details](https://okdata.online/apis/app_store/apps/get/) | `app_store.apps.get` | Product | $0.0025 per call |
| [App Store reviews](https://okdata.online/apis/app_store/apps/reviews/list/) | `app_store.apps.reviews.list` | Review[] | $0.0025 per call · about 50 reviews per page |
| [App Store app search](https://okdata.online/apis/app_store/apps/search/) | `app_store.search.apps` | Product[] | $0.0025 per call · about 20 products per page |
| [App Store search suggestions](https://okdata.online/apis/app_store/suggestions/list/) | `app_store.list.search_suggestions` | Trend[] | $0.016 per call · about 10 board entries per page |
| [App Store version history](https://okdata.online/apis/app_store/apps/versions/list/) | `app_store.list.app_versions` | Post[] | $0.06 per call · about 25 posts per page |
| [App Store privacy labels](https://okdata.online/apis/app_store/apps/privacy/get/) | `app_store.get.app_privacy` | Product | $0.035 per call |
| [App Store top charts](https://okdata.online/apis/app_store/charts/apps/list/) | `app_store.list.chart_apps` | Product[] | $0.007 per call · about 100 products per page |
| [App Store similar apps](https://okdata.online/apis/app_store/apps/related/) | `app_store.related.apps` | Product[] | $0.007 per call · about 10 products per page |
| [An App Store developer's apps](https://okdata.online/apis/app_store/developers/apps/list/) | `app_store.list.developer_apps` | Product[] | $0.007 per call · about 50 products per page |

## Good for

- Product research: `app_store.apps.get`, `app_store.apps.reviews.list`, `app_store.search.apps`, `app_store.list.search_suggestions`, `app_store.list.app_versions`, `app_store.get.app_privacy`, `app_store.list.chart_apps`, `app_store.related.apps`, `app_store.list.developer_apps`
- Competitor monitoring: `app_store.apps.get`, `app_store.search.apps`, `app_store.list.app_versions`, `app_store.get.app_privacy`, `app_store.list.chart_apps`, `app_store.related.apps`, `app_store.list.developer_apps`
- Word of mouth: `app_store.apps.reviews.list`
- Trend research: `app_store.list.search_suggestions`, `app_store.list.chart_apps`
