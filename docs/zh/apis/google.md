# Google API

> 网页搜索结果、新闻、图片、购物和地图商户，以及广告透明中心里的广告主和广告。

网页版：https://okdata.online/zh/apis/google/

36 个接口，每次 $0.0025 到 $0.19。地区：海外。不需要Google账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Google 广告透明中心广告主搜索](https://okdata.online/zh/apis/google/advertisers/search/) | `google.search.advertisers` | Advertiser[] | $0.005/次 · 每页约 10 个广告主 |
| [Google 广告主的广告](https://okdata.online/zh/apis/google/advertisers/ads/list/) | `google.list.advertiser_ads` | Ad[] | $0.005/次 · 每页约 40 条广告 |
| [Google 网页搜索](https://okdata.online/zh/apis/google/search/) | `google.search` | Serp | $0.012/次 |
| [Google 新闻搜索](https://okdata.online/zh/apis/google/news/search/) | `google.news.search` | NewsArticle[] | $0.007/次 · 每页约 100 条结果 |
| [Google 图片搜索](https://okdata.online/zh/apis/google/images/search/) | `google.images.search` | ImageResult[] | $0.012/次 · 每页约 20 条结果 |
| [Google 购物搜索](https://okdata.online/zh/apis/google/shopping/search/) | `google.shopping.search` | Product[] | $0.012/次 · 每页约 40 个商品 |
| [Google 地图商户搜索](https://okdata.online/zh/apis/google/maps/places/search/) | `google.maps.places.search` | Place[] | $0.007/次 · 每页约 20 条结果 |
| [Google 趋势：当下热搜](https://okdata.online/zh/apis/google/trends/trending/list/) | `google.trends.trending.list` | Trend[] | $0.012/次 · 每页约 100 条榜单 |
| [Google 搜索联想词](https://okdata.online/zh/apis/google/suggestions/list/) | `google.suggestions.list` | Trend[] | $0.012/次 · 每页约 15 条榜单 |
| [Google 视频搜索](https://okdata.online/zh/apis/google/videos/search/) | `google.videos.search` | Serp | $0.012/次 |
| [Google 学术搜索](https://okdata.online/zh/apis/google/scholar/search/) | `google.scholar.search` | Serp | $0.012/次 |
| [Google 专利搜索](https://okdata.online/zh/apis/google/patents/search/) | `google.patents.search` | Serp | $0.012/次 |
| [Google 招聘搜索](https://okdata.online/zh/apis/google/jobs/search/) | `google.jobs.search` | Job[] | $0.012/次 · 每页约 10 条结果 |
| [Google 地图地点详情](https://okdata.online/zh/apis/google/maps/places/get/) | `google.maps.places.get` | Place | $0.0035/次 |
| [Google 地图评论](https://okdata.online/zh/apis/google/maps/places/reviews/list/) | `google.maps.places.reviews.list` | Review[] | $0.0035/次 · 每页约 20 条评价 |
| [Google 广告详情](https://okdata.online/zh/apis/google/ads/get/) | `google.get.ad` | Ad | $0.005/次 |
| [Google 下架广告](https://okdata.online/zh/apis/google/ads/removed/list/) | `google.list.removed_ads` | Ad[] | $0.19/次 · 每页约 100 条广告 |
| [Google 下架广告详情](https://okdata.online/zh/apis/google/ads/removed/get/) | `google.get.removed_ad` | Ad | $0.035/次 |
| [Google 选举广告](https://okdata.online/zh/apis/google/ads/political/list/) | `google.list.political_ads` | Ad[] | $0.016/次 · 每页约 100 条广告 |
| [Google 选举广告主排行](https://okdata.online/zh/apis/google/advertisers/political/list/) | `google.list.political_advertisers` | Advertiser[] | $0.012/次 · 每页约 100 个广告主 |
| [Google 广告主资料](https://okdata.online/zh/apis/google/advertisers/get/) | `google.get.advertiser` | Advertiser | $0.0035/次 |
| [Google Trends 搜索热度走势](https://okdata.online/zh/apis/google/trends/interest/history/) | `google.history.search_interest` | KeywordHistory[] | $0.022/次 · 每页约 5 条结果 |
| [Google 新闻头条](https://okdata.online/zh/apis/google/news/headlines/list/) | `google.list.news_headlines` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻话题](https://okdata.online/zh/apis/google/news/topics/list/) | `google.list.news_topics` | Topic[] | $0.007/次 · 每页约 10 条结果 |
| [Google 新闻分话题](https://okdata.online/zh/apis/google/news/topic_articles/list/) | `google.list.topic_news` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻本地新闻](https://okdata.online/zh/apis/google/news/local/list/) | `google.list.local_news` | NewsArticle[] | $0.035/次 · 每页约 20 条结果 |
| [Google 新闻上某家媒体的报道](https://okdata.online/zh/apis/google/news/publisher/list/) | `google.list.publisher_news` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻同一事件的报道](https://okdata.online/zh/apis/google/news/story/list/) | `google.list.story_coverage` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻突发](https://okdata.online/zh/apis/google/news/breaking/list/) | `google.list.breaking_news` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻：某个人物、公司或地点](https://okdata.online/zh/apis/google/news/entity/list/) | `google.list.entity_news` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google 新闻话题分栏](https://okdata.online/zh/apis/google/news/topic_sections/list/) | `google.list.topic_sections` | Topic[] | $0.007/次 · 每页约 10 条结果 |
| [Google 新闻分栏新闻](https://okdata.online/zh/apis/google/news/section/list/) | `google.list.section_news` | NewsArticle[] | $0.016/次 · 每页约 20 条结果 |
| [Google News 版本列表](https://okdata.online/zh/apis/google/news/editions/list/) | `google.list.news_editions` | Topic[] | $0.007/次 · 每页约 50 条结果 |
| [Google 地图搜索联想词](https://okdata.online/zh/apis/google/maps/suggestions/list/) | `google.list.maps_suggestions` | Trend[] | $0.0025/次 · 每页约 5 条榜单 |
| [Google Lens 以图搜图](https://okdata.online/zh/apis/google/images/search_by_image/) | `google.search.images_by_image` | ImageResult[] | $0.007/次 · 每页约 60 条结果 |
| [Google Trends 分地区搜索热度](https://okdata.online/zh/apis/google/trends/interest/regions/list/) | `google.list.search_interest_regions` | RegionInterest[] | $0.007/次 · 每页约 50 条结果 |

## 适合做什么

- 广告情报: `google.search.advertisers`, `google.list.advertiser_ads`, `google.get.ad`, `google.list.removed_ads`, `google.get.removed_ad`, `google.list.political_ads`, `google.list.political_advertisers`, `google.get.advertiser`
- 竞品监控: `google.list.advertiser_ads`, `google.search`, `google.news.search`, `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.jobs.search`, `google.maps.places.get`, `google.maps.places.reviews.list`, `google.get.ad`, `google.get.advertiser`, `google.list.publisher_news`, `google.list.entity_news`, `google.list.maps_suggestions`
- 内容调研: `google.search`, `google.images.search`, `google.suggestions.list`, `google.videos.search`, `google.scholar.search`, `google.list.news_headlines`, `google.list.topic_news`, `google.list.local_news`, `google.list.entity_news`, `google.list.section_news`, `google.search.images_by_image`
- 口碑分析: `google.news.search`, `google.maps.places.reviews.list`, `google.list.local_news`, `google.list.publisher_news`, `google.list.story_coverage`, `google.list.breaking_news`
- 选品定价: `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.maps.places.get`, `google.search.images_by_image`
- 热点研究: `google.trends.trending.list`, `google.history.search_interest`, `google.list.news_headlines`, `google.list.news_topics`, `google.list.topic_news`, `google.list.story_coverage`, `google.list.breaking_news`, `google.list.topic_sections`, `google.list.section_news`, `google.list.news_editions`, `google.list.maps_suggestions`, `google.list.search_interest_regions`
