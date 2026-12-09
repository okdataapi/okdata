# Google API

> Web search results, News, Images, Shopping and Maps places, and advertisers and their ads in the Ads Transparency Center.

Canonical page: https://okdata.online/apis/google/

15 endpoints, $0.003 to $0.01 per call. Region: Global. No Google login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/) | `google.advertisers.search` | Advertiser[] | $0.004 per call · about 10 advertisers per page |
| [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/) | `google.advertisers.ads.list` | Ad[] | $0.004 per call · about 40 ads per page |
| [Google web search](https://okdata.online/apis/google/search/) | `google.search` | Serp | $0.01 per call |
| [Google News search](https://okdata.online/apis/google/news/search/) | `google.news.search` | NewsArticle[] | $0.005 per call · about 100 results per page |
| [Google Images search](https://okdata.online/apis/google/images/search/) | `google.images.search` | ImageResult[] | $0.01 per call · about 20 results per page |
| [Google Shopping search](https://okdata.online/apis/google/shopping/search/) | `google.shopping.search` | Product[] | $0.01 per call · about 40 products per page |
| [Google Maps place search](https://okdata.online/apis/google/maps/places/search/) | `google.maps.places.search` | Place[] | $0.005 per call · about 20 results per page |
| [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/) | `google.trends.trending.list` | Trend[] | $0.01 per call · about 100 board entries per page |
| [Google search suggestions](https://okdata.online/apis/google/suggestions/list/) | `google.suggestions.list` | Trend[] | $0.01 per call · about 15 board entries per page |
| [Google Videos search](https://okdata.online/apis/google/videos/search/) | `google.videos.search` | Serp | $0.01 per call |
| [Google Scholar search](https://okdata.online/apis/google/scholar/search/) | `google.scholar.search` | Serp | $0.01 per call |
| [Google Patents search](https://okdata.online/apis/google/patents/search/) | `google.patents.search` | Serp | $0.01 per call |
| [Google Jobs search](https://okdata.online/apis/google/jobs/search/) | `google.jobs.search` | Job[] | $0.01 per call · about 10 results per page |
| [Google Maps place detail](https://okdata.online/apis/google/maps/places/get/) | `google.maps.places.get` | Place | $0.003 per call |
| [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/) | `google.maps.places.reviews.list` | Review[] | $0.003 per call · about 20 reviews per page |

## Good for

- Ad intelligence: `google.advertisers.search`, `google.advertisers.ads.list`
- Competitor monitoring: `google.advertisers.ads.list`, `google.search`, `google.news.search`, `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.jobs.search`, `google.maps.places.get`, `google.maps.places.reviews.list`
- Content research: `google.search`, `google.images.search`, `google.suggestions.list`, `google.videos.search`, `google.scholar.search`
- Word of mouth: `google.news.search`, `google.maps.places.reviews.list`
- Product research: `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.maps.places.get`
- Trend research: `google.trends.trending.list`
