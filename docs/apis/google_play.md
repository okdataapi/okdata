# Google Play API

> Android apps in any country's store: search, app details with installs and star breakdown, and users' reviews.

Canonical page: https://okdata.online/apis/google_play/

3 endpoints, $0.003 per call. Region: Global. No Google Play login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Google Play app search](https://okdata.online/apis/google_play/apps/search/) | `google_play.apps.search` | Product[] | $0.003 per call · about 20 products per page |
| [Google Play app details](https://okdata.online/apis/google_play/apps/get/) | `google_play.apps.get` | Product | $0.003 per call |
| [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/) | `google_play.apps.reviews.list` | Review[] | $0.003 per call · about 40 reviews per page |

## Good for

- Product research: `google_play.apps.search`, `google_play.apps.get`, `google_play.apps.reviews.list`
- Competitor monitoring: `google_play.apps.search`, `google_play.apps.get`
- Word of mouth: `google_play.apps.reviews.list`
