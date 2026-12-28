# RegionInterest

> A region of a country on Google Trends (a state, province or prefecture) and each keyword's figure there: with one keyword its interest, 0 to 100 against the region with the most; with several, each one's share of the searches for all of them.

Canonical page: https://okdata.online/docs/objects/region_interest/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `code` | string \| null | Google Trends' code for the region: ISO 3166-2, such as US-CA or JP-13. |
| `name` | string | The region's name, in English. |
| `rank` | integer | Its place in Google Trends' list, from 1. |
| `keywords` | RegionKeyword[] | Each keyword's figure in the region, in the order asked. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### RegionKeyword

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword. |
| `value` | number \| null | With one keyword: its interest in the region, 0 to 100, where 100 is the region with the most. With several: its share of the searches for all of them in the region, in percent. null where Google Trends has too little data. |

## Endpoints that return a RegionInterest

- [Google Trends interest by region](https://okdata.online/apis/google/trends/interest/regions/list/) (`google.list.search_interest_regions`): $0.007 per call · about 50 results per page
