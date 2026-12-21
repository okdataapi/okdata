# Google API

> 网页搜索结果、新闻、图片、购物和地图商户，以及广告透明中心里的广告主和广告。

网页版：https://okdata.online/zh/apis/google/

21 个接口，每次 $0.0035 到 $0.19。地区：海外。不需要Google账号或 Cookie。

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

## 适合做什么

- 广告情报: `google.search.advertisers`, `google.list.advertiser_ads`, `google.get.ad`, `google.list.removed_ads`, `google.get.removed_ad`, `google.list.political_ads`, `google.list.political_advertisers`, `google.get.advertiser`
- 竞品监控: `google.list.advertiser_ads`, `google.search`, `google.news.search`, `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.jobs.search`, `google.maps.places.get`, `google.maps.places.reviews.list`, `google.get.ad`, `google.get.advertiser`
- 内容调研: `google.search`, `google.images.search`, `google.suggestions.list`, `google.videos.search`, `google.scholar.search`
- 口碑分析: `google.news.search`, `google.maps.places.reviews.list`
- 选品定价: `google.shopping.search`, `google.maps.places.search`, `google.patents.search`, `google.maps.places.get`
- 热点研究: `google.trends.trending.list`
