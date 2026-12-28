# Google Play API

> Android apps in any country's store: search and the searches it suggests, app details with installs and star breakdown, and users' reviews.

Canonical page: https://okdata.online/apis/google_play/

13 endpoints, $0.0035 to $0.035 per call. Region: Global. No Google Play login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Google Play app search](https://okdata.online/apis/google_play/apps/search/) | `google_play.apps.search` | Product[] | $0.0035 per call · about 20 products per page |
| [Google Play app details](https://okdata.online/apis/google_play/apps/get/) | `google_play.apps.get` | Product | $0.0035 per call |
| [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/) | `google_play.apps.reviews.list` | Review[] | $0.0035 per call · about 40 reviews per page |
| [Google Play top charts](https://okdata.online/apis/google_play/charts/apps/list/) | `google_play.list.chart_apps` | Product[] | $0.007 per call · about 200 products per page |
| [Google Play similar apps](https://okdata.online/apis/google_play/apps/related/) | `google_play.related.apps` | Product[] | $0.007 per call · about 50 products per page |
| [Google Play developer's apps](https://okdata.online/apis/google_play/developers/apps/list/) | `google_play.list.developer_apps` | Product[] | $0.005 per call · about 50 products per page |
| [Google Play data safety](https://okdata.online/apis/google_play/apps/data_safety/get/) | `google_play.get.app_data_safety` | Product | $0.007 per call |
| [Google Play app permissions](https://okdata.online/apis/google_play/apps/permissions/get/) | `google_play.get.app_permissions` | Product | $0.007 per call |
| [Google Play book details](https://okdata.online/apis/google_play/books/get/) | `google_play.get.book` | Product | $0.007 per call |
| [Google Play book reviews](https://okdata.online/apis/google_play/books/reviews/list/) | `google_play.list.book_reviews` | Review[] | $0.035 per call · about 1000 reviews per page |
| [Google Play book categories](https://okdata.online/apis/google_play/books/categories/list/) | `google_play.list.book_categories` | ProductCategory[] | $0.007 per call · about 70 results per page |
| [Google Play books in a category](https://okdata.online/apis/google_play/categories/books/list/) | `google_play.list.category_books` | Product[] | $0.007 per call · about 100 products per page |
| [Google Play search suggestions](https://okdata.online/apis/google_play/suggestions/list/) | `google_play.list.search_suggestions` | Trend[] | $0.016 per call · about 5 board entries per page |

## Good for

- Product research: `google_play.apps.search`, `google_play.apps.get`, `google_play.apps.reviews.list`, `google_play.list.chart_apps`, `google_play.related.apps`, `google_play.list.developer_apps`, `google_play.get.app_data_safety`, `google_play.get.app_permissions`, `google_play.get.book`, `google_play.list.book_reviews`, `google_play.list.book_categories`, `google_play.list.category_books`, `google_play.list.search_suggestions`
- Competitor monitoring: `google_play.apps.search`, `google_play.apps.get`, `google_play.list.chart_apps`, `google_play.related.apps`, `google_play.list.developer_apps`, `google_play.get.app_data_safety`, `google_play.get.app_permissions`, `google_play.get.book`
- Word of mouth: `google_play.apps.reviews.list`, `google_play.list.book_reviews`
- Trend research: `google_play.list.chart_apps`, `google_play.list.category_books`, `google_play.list.search_suggestions`
