# Google API

> Web search results, News, Images, Shopping and Maps places, and advertisers and their ads in the Ads Transparency Center.

Canonical page: https://okdata.online/apis/google/

36 endpoints, $0.0025 to $0.19 per call. Region: Global. No Google login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/) | `google.search.advertisers` | Advertiser[] | $0.005 per call · about 10 advertisers per page |
| [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/) | `google.list.advertiser_ads` | Ad[] | $0.005 per call · about 40 ads per page |
| [Google web search](https://okdata.online/apis/google/search/) | `google.search` | Serp | $0.012 per call |
| [Google News search](https://okdata.online/apis/google/news/search/) | `google.news.search` | NewsArticle[] | $0.007 per call · about 100 results per page |
| [Google Images search](https://okdata.online/apis/google/images/search/) | `google.images.search` | ImageResult[] | $0.012 per call · about 20 results per page |
| [Google Shopping search](https://okdata.online/apis/google/shopping/search/) | `google.shopping.search` | Product[] | $0.012 per call · about 40 products per page |
| [Google Maps place search](https://okdata.online/apis/google/maps/places/search/) | `google.maps.places.search` | Place[] | $0.007 per call · about 20 results per page |
| [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/) | `google.trends.trending.list` | Trend[] | $0.012 per call · about 100 board entries per page |
| [Google search suggestions](https://okdata.online/apis/google/suggestions/list/) | `google.suggestions.list` | Trend[] | $0.012 per call · about 15 board entries per page |
| [Google Videos search](https://okdata.online/apis/google/videos/search/) | `google.videos.search` | Serp | $0.012 per call |
| [Google Scholar search](https://okdata.online/apis/google/scholar/search/) | `google.scholar.search` | Serp | $0.012 per call |
| [Google Patents search](https://okdata.online/apis/google/patents/search/) | `google.patents.search` | Serp | $0.012 per call |
| [Google Jobs search](https://okdata.online/apis/google/jobs/search/) | `google.jobs.search` | Job[] | $0.012 per call · about 10 results per page |
| [Google Maps place detail](https://okdata.online/apis/google/maps/places/get/) | `google.maps.places.get` | Place | $0.0035 per call |
| [Google Maps reviews](https://okdata.online/apis/google/maps/places/reviews/list/) | `google.maps.places.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |
| [Google ad detail](https://okdata.online/apis/google/ads/get/) | `google.get.ad` | Ad | $0.005 per call |
| [Google removed ads](https://okdata.online/apis/google/ads/removed/list/) | `google.list.removed_ads` | Ad[] | $0.19 per call · about 100 ads per page |
| [Google removed ad detail](https://okdata.online/apis/google/ads/removed/get/) | `google.get.removed_ad` | Ad | $0.035 per call |
| [Google election ads](https://okdata.online/apis/google/ads/political/list/) | `google.list.political_ads` | Ad[] | $0.016 per call · about 100 ads per page |
| [Google top election advertisers](https://okdata.online/apis/google/advertisers/political/list/) | `google.list.political_advertisers` | Advertiser[] | $0.012 per call · about 100 advertisers per page |
| [Google advertiser profile](https://okdata.online/apis/google/advertisers/get/) | `google.get.advertiser` | Advertiser | $0.0035 per call |
| [Google Trends interest over time](https://okdata.online/apis/google/trends/interest/history/) | `google.history.search_interest` | KeywordHistory[] | $0.022 per call · about 5 results per page |
| [Google News top stories](https://okdata.online/apis/google/news/headlines/list/) | `google.list.news_headlines` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News topics](https://okdata.online/apis/google/news/topics/list/) | `google.list.news_topics` | Topic[] | $0.007 per call · about 10 results per page |
| [Google News by topic](https://okdata.online/apis/google/news/topic_articles/list/) | `google.list.topic_news` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News local news](https://okdata.online/apis/google/news/local/list/) | `google.list.local_news` | NewsArticle[] | $0.035 per call · about 20 results per page |
| [A publisher's news on Google News](https://okdata.online/apis/google/news/publisher/list/) | `google.list.publisher_news` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News story coverage](https://okdata.online/apis/google/news/story/list/) | `google.list.story_coverage` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News breaking news](https://okdata.online/apis/google/news/breaking/list/) | `google.list.breaking_news` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News about a person, company or place](https://okdata.online/apis/google/news/entity/list/) | `google.list.entity_news` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News topic sections](https://okdata.online/apis/google/news/topic_sections/list/) | `google.list.topic_sections` | Topic[] | $0.007 per call · about 10 results per page |
| [Google News section](https://okdata.online/apis/google/news/section/list/) | `google.list.section_news` | NewsArticle[] | $0.016 per call · about 20 results per page |
| [Google News editions](https://okdata.online/apis/google/news/editions/list/) | `google.list.news_editions` | Topic[] | $0.007 per call · about 50 results per page |
| [Google Maps search suggestions](https://okdata.online/apis/google/maps/suggestions/list/) | `google.list.maps_suggestions` | Trend[] | $0.0025 per call · about 5 board entries per page |
| [Google Lens search by image](https://okdata.online/apis/google/images/search_by_image/) | `google.search.images_by_image` | ImageResult[] | $0.007 per call · about 60 results per page |
| [Google Trends interest by region](https://okdata.online/apis/google/trends/interest/regions/list/) | `google.list.search_interest_regions` | RegionInterest[] | $0.007 per call · about 50 results per page |

## Good for

- Ad intelligence: `google.search.advertisers`, `google.list.advertiser_ads`, `google.get.ad`, `google.list.removed_ads`, `google.get.removed_ad`, `google.list.political_ads`, `google.list.political_advertisers`, `google.get.advertiser`
- Competitor monitoring: `google.list.advertiser_ads`, `google.search`, `google.news.search`, `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.jobs.search`, `google.maps.places.get`, `google.maps.places.reviews.list`, `google.get.ad`, `google.get.advertiser`, `google.list.publisher_news`, `google.list.entity_news`, `google.list.maps_suggestions`
- Content research: `google.search`, `google.images.search`, `google.suggestions.list`, `google.videos.search`, `google.scholar.search`, `google.list.news_headlines`, `google.list.topic_news`, `google.list.local_news`, `google.list.entity_news`, `google.list.section_news`, `google.search.images_by_image`
- Word of mouth: `google.news.search`, `google.maps.places.reviews.list`, `google.list.local_news`, `google.list.publisher_news`, `google.list.story_coverage`, `google.list.breaking_news`
- Product research: `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.maps.places.get`, `google.search.images_by_image`
- Trend research: `google.trends.trending.list`, `google.history.search_interest`, `google.list.news_headlines`, `google.list.news_topics`, `google.list.topic_news`, `google.list.story_coverage`, `google.list.breaking_news`, `google.list.topic_sections`, `google.list.section_news`, `google.list.news_editions`, `google.list.maps_suggestions`, `google.list.search_interest_regions`
