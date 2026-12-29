# Trend

> One row of a hot search or trending board.

Canonical page: https://okdata.online/docs/objects/trend/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Position on the board, 1 is the top. |
| `name` | string | The topic or search term. |
| `heat` | number \| null | The heat score the platform shows; scales differ by platform. |
| `url` | string \| null | Link to the topic page, if there is one. |
| `platform` | string | The platform whose list the entry is on, e.g. weibo: what tells entries apart on all.trends.list. |

## Endpoints that return a Trend

- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) (`douyin.list.trends`): $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) (`xiaohongshu.list.trends`): $0.035 per call · about 20 board entries per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) (`bilibili.list.trends`): $0.0025 per call · about 50 board entries per page
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) (`weibo.list.trends`): $0.0025 per call · about 50 board entries per page
- [Reddit trending searches](https://okdata.online/apis/reddit/trends/list/) (`reddit.list.trends`): $0.0025 per call · about 6 board entries per page
- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/) (`kuaishou.list.trends`): $0.0025 per call · about 51 board entries per page
- [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/) (`zhihu.list.trends`): $0.0025 per call · about 30 board entries per page
- [Douyin index: live hot topics](https://okdata.online/apis/douyin/index/trends/list/) (`douyin.list.index_trends`): $0.0025 per call · about 30 board entries per page
- [TikTok search suggestions](https://okdata.online/apis/tiktok/suggestions/list/) (`tiktok.list.search_suggestions`): $0.0025 per call · about 10 board entries per page
- [JD.com trending searches](https://okdata.online/apis/jd/trends/list/) (`jd.list.trends`): $0.007 per call · about 14 board entries per page
- [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/) (`baidu.tieba.trends.list`): $0.035 per call · about 30 board entries per page
- [Toutiao hot board](https://okdata.online/apis/toutiao/trends/list/) (`toutiao.trends.list`): $0.0025 per call · about 50 board entries per page
- [Baidu hot search](https://okdata.online/apis/baidu/trends/list/) (`baidu.trends.list`): $0.0025 per call · about 50 board entries per page
- [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/) (`google.trends.trending.list`): $0.012 per call · about 100 board entries per page
- [Google search suggestions](https://okdata.online/apis/google/suggestions/list/) (`google.suggestions.list`): $0.012 per call · about 15 board entries per page
- [Lemon8 hot searches](https://okdata.online/apis/lemon8/trends/list/) (`lemon8.trends.list`): $0.0025 per call · about 10 board entries per page
- [Douyin hotspot boards](https://okdata.online/apis/douyin/hotspots/list/) (`douyin.hotspots.list`): $0.0025 per call · about 50 board entries per page
- [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/) (`kuaishou.hotspots.list`): $0.0025 per call · about 50 board entries per page
- [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/) (`kuaishou.brands.trending`): $0.0025 per call · about 50 board entries per page
- [Weibo category boards](https://okdata.online/apis/weibo/hotspots/list/) (`weibo.hotspots.list`): $0.0025 per call · about 50 board entries per page
- [Shopee trending searches](https://okdata.online/apis/shopee/trends/list/) (`shopee.trends.list`): $0.0025 per call · about 35 board entries per page
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/) (`all.trends.list`): $0.035 per call · about 400 board entries per page
- [TikTok trending hashtags](https://okdata.online/apis/tiktok/trends/hashtags/list/) (`tiktok.trends.hashtags.list`): $0.0025 per call · about 50 board entries per page
- [TikTok trending hashtags, past days](https://okdata.online/apis/tiktok/trends/hashtags/history/) (`tiktok.trends.hashtags.history`): $0.0025 per call · about 150 board entries per page
- [TikTok trending searches](https://okdata.online/apis/tiktok/trends/keywords/list/) (`tiktok.trends.keywords.list`): $0.0025 per call · about 100 board entries per page
- [YouTube search suggestions](https://okdata.online/apis/youtube/suggestions/list/) (`youtube.suggestions.list`): $0.0025 per call · about 14 board entries per page
- [Threads trending now](https://okdata.online/apis/threads/trends/list/) (`threads.trends.list`): $0.0025 per call · about 15 board entries per page
- [Pinterest trending keywords](https://okdata.online/apis/pinterest/keywords/trending/) (`pinterest.trending.keywords`): $0.095 per call · about 50 board entries per page
- [Alibaba.com trending searches](https://okdata.online/apis/alibaba_intl/trends/list/) (`alibaba_intl.list.trends`): $0.007 per call · about 18 board entries per page
- [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/) (`pinduoduo.list.trends`): $0.007 per call · about 20 board entries per page
- [Reddit search suggestions](https://okdata.online/apis/reddit/suggestions/list/) (`reddit.list.suggestions`): $0.0025 per call · about 5 board entries per page
- [TikTok Shop search suggestions](https://okdata.online/apis/tiktok/shop/suggestions/list/) (`tiktok.list.shop_search_suggestions`): $0.0025 per call · about 20 board entries per page
- [TikTok video comment keywords](https://okdata.online/apis/tiktok/videos/comment_keywords/list/) (`tiktok.list.video_comment_keywords`): $0.0025 per call · about 20 board entries per page
- [Twitch top categories](https://okdata.online/apis/twitch/categories/trending/) (`twitch.trending.categories`): $0.0035 per call · about 10 board entries per page
- [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/) (`trendyol.trending.keywords`): $0.007 per call · about 10 board entries per page
- [Douyin video comment keywords](https://okdata.online/apis/douyin/videos/comment_keywords/list/) (`douyin.list.video_comment_keywords`): $0.0025 per call · about 20 board entries per page
- [Douyin trending effects](https://okdata.online/apis/douyin/props/trending/) (`douyin.trending.props`): $0.0025 per call · about 20 board entries per page
- [Douyin brand boards](https://okdata.online/apis/douyin/brands/trending/) (`douyin.trending.brands`): $0.0025 per call · about 30 board entries per page
- [What a Douyin account's fans search](https://okdata.online/apis/douyin/users/fans/interest_searches/list/) (`douyin.list.user_fan_interest_searches`): $0.0025 per call · about 100 board entries per page
- [Douyin index: hot keywords and topics by vertical](https://okdata.online/apis/douyin/index/verticals/trending/) (`douyin.trending.index_vertical`): $0.0025 per call · about 50 board entries per page
- [Douyin hot boards over the last hours](https://okdata.online/apis/douyin/hotspots/history/) (`douyin.history.hotspots`): $0.0025 per call · about 300 board entries per page
- [Zhuanzhuan search hot words](https://okdata.online/apis/zhuanzhuan/trends/list/) (`zhuanzhuan.list.trends`): $0.007 per call · about 20 board entries per page
- [Tencent hot searches](https://okdata.online/apis/news/tencent/trends/list/) (`news.trending.tencent_hot_searches`): $0.0025 per call · about 40 board entries per page
- [Zhihu search discoveries](https://okdata.online/apis/zhihu/search_discoveries/list/) (`zhihu.list.search_discoveries`): $0.0025 per call · about 12 board entries per page
- [Pipixia hot searches](https://okdata.online/apis/pipixia/trends/list/) (`pipixia.list.trends`): $0.0025 per call · about 10 board entries per page
- [Zhihu hot searches with heat](https://okdata.online/apis/zhihu/hot_searches/list/) (`zhihu.list.hot_searches`): $0.022 per call · about 30 board entries per page
- [Craigslist search suggestions](https://okdata.online/apis/craigslist/suggestions/list/) (`craigslist.list.search_suggestions`): $0.0025 per call · about 12 board entries per page
- [YouTube top games](https://okdata.online/apis/youtube/games/trending/) (`youtube.trending.games`): $0.06 per call · about 50 board entries per page
- [Taobao trending searches](https://okdata.online/apis/taobao/trends/list/) (`taobao.list.trends`): $0.007 per call · about 10 board entries per page
- [1688 trending searches](https://okdata.online/apis/alibaba_1688/trends/list/) (`alibaba_1688.list.trends`): $0.007 per call · about 10 board entries per page
- [1688 search suggestions](https://okdata.online/apis/alibaba_1688/suggestions/list/) (`alibaba_1688.list.search_suggestions`): $0.012 per call · about 14 board entries per page
- [JD.com search suggestions](https://okdata.online/apis/jd/suggestions/list/) (`jd.list.search_suggestions`): $0.007 per call · about 13 board entries per page
- [Xianyu trending searches](https://okdata.online/apis/xianyu/trends/list/) (`xianyu.list.trends`): $0.0025 per call · about 10 board entries per page
- [Xianyu search suggestions](https://okdata.online/apis/xianyu/suggestions/list/) (`xianyu.list.search_suggestions`): $0.007 per call · about 10 board entries per page
- [Amazon search suggestions](https://okdata.online/apis/amazon/suggestions/list/) (`amazon.list.search_suggestions`): $0.0025 per call · about 10 board entries per page
- [Walmart search suggestions](https://okdata.online/apis/walmart/suggestions/list/) (`walmart.list.search_suggestions`): $0.0025 per call · about 10 board entries per page
- [Shopee search suggestions](https://okdata.online/apis/shopee/suggestions/list/) (`shopee.list.search_suggestions`): $0.0025 per call · about 10 board entries per page
- [eBay search suggestions](https://okdata.online/apis/ebay/suggestions/list/) (`ebay.list.search_suggestions`): $0.007 per call · about 10 board entries per page
- [Tokopedia search suggestions](https://okdata.online/apis/tokopedia/suggestions/list/) (`tokopedia.list.search_suggestions`): $0.007 per call · about 10 board entries per page
- [App Store search suggestions](https://okdata.online/apis/app_store/suggestions/list/) (`app_store.list.search_suggestions`): $0.016 per call · about 10 board entries per page
- [iQIYI trending searches](https://okdata.online/apis/iqiyi/trends/list/) (`iqiyi.list.trends`): $0.007 per call · about 20 board entries per page
- [Threads search suggestions](https://okdata.online/apis/threads/suggestions/list/) (`threads.list.search_suggestions`): $0.0025 per call · about 10 board entries per page
- [Google Play search suggestions](https://okdata.online/apis/google_play/suggestions/list/) (`google_play.list.search_suggestions`): $0.016 per call · about 5 board entries per page
- [Naver search suggestions](https://okdata.online/apis/naver/suggestions/list/) (`naver.list.search_suggestions`): $0.0035 per call · about 10 board entries per page
- [Google Maps search suggestions](https://okdata.online/apis/google/maps/suggestions/list/) (`google.list.maps_suggestions`): $0.0025 per call · about 5 board entries per page
- [Weibo hot searches of today](https://okdata.online/apis/weibo/trends/today/list/) (`weibo.list.today_trends`): $0.0025 per call · about 50 board entries per page
- [Xiaohongshu hot searches](https://okdata.online/apis/xiaohongshu/hot_searches/list/) (`xiaohongshu.list.hot_searches`): $0.012 per call · about 20 board entries per page
