# Craigslist API

> The city classifieds site: its city sites and categories, search-box suggestions, listings in a city by keyword, section and price, and one listing's full text, price and details. Who posted, phone numbers, emails and map positions are never given; resumes, community posts, gigs, room shares and wanted ads are left out.

Canonical page: https://okdata.online/apis/craigslist/

5 endpoints, $0.0025 to $0.0035 per call. Region: Global. No Craigslist login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Craigslist city sites](https://okdata.online/apis/craigslist/areas/list/) | `craigslist.list.areas` | SearchFilter[] | $0.0025 per call · about 707 results per page |
| [Craigslist categories](https://okdata.online/apis/craigslist/categories/list/) | `craigslist.list.categories` | SearchFilter[] | $0.0025 per call · about 178 results per page |
| [Craigslist search suggestions](https://okdata.online/apis/craigslist/suggestions/list/) | `craigslist.list.search_suggestions` | Trend[] | $0.0025 per call · about 12 board entries per page |
| [Craigslist listing search](https://okdata.online/apis/craigslist/posts/search/) | `craigslist.search.posts` | Post[] | $0.0035 per call · about 20 posts per page |
| [Craigslist listing details](https://okdata.online/apis/craigslist/posts/get/) | `craigslist.get.post` | Post | $0.0025 per call |

## Good for

- Product research: `craigslist.list.areas`, `craigslist.list.categories`, `craigslist.list.search_suggestions`, `craigslist.search.posts`, `craigslist.get.post`
- Trend research: `craigslist.list.search_suggestions`
- Competitor monitoring: `craigslist.search.posts`
