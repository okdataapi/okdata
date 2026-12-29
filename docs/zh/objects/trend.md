# Trend

> 热搜榜或趋势榜上的一条。

网页版：https://okdata.online/zh/docs/objects/trend/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 榜单排名，1 为第一。 |
| `name` | string | 话题或搜索词。 |
| `heat` | number \| null | 平台给出的热度值，各平台口径不同。 |
| `url` | string \| null | 话题页链接（有的话）。 |
| `platform` | string | 条目来自哪个平台的榜单，比如 weibo；全网热榜（all.trends.list）靠它区分来源。 |

## 返回 Trend 的接口

- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) (`douyin.list.trends`): $0.0025/次 · 每页约 50 条榜单
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) (`xiaohongshu.list.trends`): $0.035/次 · 每页约 20 条榜单
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) (`bilibili.list.trends`): $0.0025/次 · 每页约 50 条榜单
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) (`weibo.list.trends`): $0.0025/次 · 每页约 50 条榜单
- [Reddit 趋势搜索](https://okdata.online/zh/apis/reddit/trends/list/) (`reddit.list.trends`): $0.0025/次 · 每页约 6 条榜单
- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/) (`kuaishou.list.trends`): $0.0025/次 · 每页约 51 条榜单
- [知乎热榜](https://okdata.online/zh/apis/zhihu/trends/list/) (`zhihu.list.trends`): $0.0025/次 · 每页约 30 条榜单
- [抖音巨量算数实时热点](https://okdata.online/zh/apis/douyin/index/trends/list/) (`douyin.list.index_trends`): $0.0025/次 · 每页约 30 条榜单
- [TikTok 搜索联想词](https://okdata.online/zh/apis/tiktok/suggestions/list/) (`tiktok.list.search_suggestions`): $0.0025/次 · 每页约 10 条榜单
- [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/) (`jd.list.trends`): $0.007/次 · 每页约 14 条榜单
- [百度贴吧热议榜](https://okdata.online/zh/apis/baidu/tieba/trends/list/) (`baidu.tieba.trends.list`): $0.035/次 · 每页约 30 条榜单
- [头条热榜](https://okdata.online/zh/apis/toutiao/trends/list/) (`toutiao.trends.list`): $0.0025/次 · 每页约 50 条榜单
- [百度热搜](https://okdata.online/zh/apis/baidu/trends/list/) (`baidu.trends.list`): $0.0025/次 · 每页约 50 条榜单
- [Google 趋势：当下热搜](https://okdata.online/zh/apis/google/trends/trending/list/) (`google.trends.trending.list`): $0.012/次 · 每页约 100 条榜单
- [Google 搜索联想词](https://okdata.online/zh/apis/google/suggestions/list/) (`google.suggestions.list`): $0.012/次 · 每页约 15 条榜单
- [Lemon8 热搜](https://okdata.online/zh/apis/lemon8/trends/list/) (`lemon8.trends.list`): $0.0025/次 · 每页约 10 条榜单
- [抖音热点榜](https://okdata.online/zh/apis/douyin/hotspots/list/) (`douyin.hotspots.list`): $0.0025/次 · 每页约 50 条榜单
- [快手分类热榜](https://okdata.online/zh/apis/kuaishou/hotspots/list/) (`kuaishou.hotspots.list`): $0.0025/次 · 每页约 50 条榜单
- [快手品牌榜](https://okdata.online/zh/apis/kuaishou/brands/trending/) (`kuaishou.brands.trending`): $0.0025/次 · 每页约 50 条榜单
- [微博分类热榜](https://okdata.online/zh/apis/weibo/hotspots/list/) (`weibo.hotspots.list`): $0.0025/次 · 每页约 50 条榜单
- [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/) (`shopee.trends.list`): $0.0025/次 · 每页约 35 条榜单
- [全网热榜](https://okdata.online/zh/apis/all/trends/list/) (`all.trends.list`): $0.035/次 · 每页约 400 条榜单
- [TikTok 趋势话题榜](https://okdata.online/zh/apis/tiktok/trends/hashtags/list/) (`tiktok.trends.hashtags.list`): $0.0025/次 · 每页约 50 条榜单
- [TikTok 趋势话题榜往期](https://okdata.online/zh/apis/tiktok/trends/hashtags/history/) (`tiktok.trends.hashtags.history`): $0.0025/次 · 每页约 150 条榜单
- [TikTok 趋势搜索词](https://okdata.online/zh/apis/tiktok/trends/keywords/list/) (`tiktok.trends.keywords.list`): $0.0025/次 · 每页约 100 条榜单
- [YouTube 搜索联想词](https://okdata.online/zh/apis/youtube/suggestions/list/) (`youtube.suggestions.list`): $0.0025/次 · 每页约 14 条榜单
- [Threads 热门话题](https://okdata.online/zh/apis/threads/trends/list/) (`threads.trends.list`): $0.0025/次 · 每页约 15 条榜单
- [Pinterest 热门搜索词](https://okdata.online/zh/apis/pinterest/keywords/trending/) (`pinterest.trending.keywords`): $0.095/次 · 每页约 50 条榜单
- [阿里巴巴国际站热门搜索](https://okdata.online/zh/apis/alibaba_intl/trends/list/) (`alibaba_intl.list.trends`): $0.007/次 · 每页约 18 条榜单
- [拼多多热搜词](https://okdata.online/zh/apis/pinduoduo/trends/list/) (`pinduoduo.list.trends`): $0.007/次 · 每页约 20 条榜单
- [Reddit 搜索联想词](https://okdata.online/zh/apis/reddit/suggestions/list/) (`reddit.list.suggestions`): $0.0025/次 · 每页约 5 条榜单
- [TikTok Shop 搜索联想词](https://okdata.online/zh/apis/tiktok/shop/suggestions/list/) (`tiktok.list.shop_search_suggestions`): $0.0025/次 · 每页约 20 条榜单
- [TikTok 视频评论关键词](https://okdata.online/zh/apis/tiktok/videos/comment_keywords/list/) (`tiktok.list.video_comment_keywords`): $0.0025/次 · 每页约 20 条榜单
- [Twitch 热门分类](https://okdata.online/zh/apis/twitch/categories/trending/) (`twitch.trending.categories`): $0.0035/次 · 每页约 10 条榜单
- [Trendyol 热搜词](https://okdata.online/zh/apis/trendyol/keywords/trending/) (`trendyol.trending.keywords`): $0.007/次 · 每页约 10 条榜单
- [抖音视频评论关键词](https://okdata.online/zh/apis/douyin/videos/comment_keywords/list/) (`douyin.list.video_comment_keywords`): $0.0025/次 · 每页约 20 条榜单
- [抖音热门道具榜](https://okdata.online/zh/apis/douyin/props/trending/) (`douyin.trending.props`): $0.0025/次 · 每页约 20 条榜单
- [抖音品牌热榜](https://okdata.online/zh/apis/douyin/brands/trending/) (`douyin.trending.brands`): $0.0025/次 · 每页约 30 条榜单
- [抖音账号粉丝搜索的词](https://okdata.online/zh/apis/douyin/users/fans/interest_searches/list/) (`douyin.list.user_fan_interest_searches`): $0.0025/次 · 每页约 100 条榜单
- [抖音巨量算数垂类热词和热门话题](https://okdata.online/zh/apis/douyin/index/verticals/trending/) (`douyin.trending.index_vertical`): $0.0025/次 · 每页约 50 条榜单
- [抖音热榜历史](https://okdata.online/zh/apis/douyin/hotspots/history/) (`douyin.history.hotspots`): $0.0025/次 · 每页约 300 条榜单
- [转转搜索热词](https://okdata.online/zh/apis/zhuanzhuan/trends/list/) (`zhuanzhuan.list.trends`): $0.007/次 · 每页约 20 条榜单
- [腾讯热搜榜](https://okdata.online/zh/apis/news/tencent/trends/list/) (`news.trending.tencent_hot_searches`): $0.0025/次 · 每页约 40 条榜单
- [知乎搜索发现](https://okdata.online/zh/apis/zhihu/search_discoveries/list/) (`zhihu.list.search_discoveries`): $0.0025/次 · 每页约 12 条榜单
- [皮皮虾热搜词](https://okdata.online/zh/apis/pipixia/trends/list/) (`pipixia.list.trends`): $0.0025/次 · 每页约 10 条榜单
- [知乎热搜（带热度）](https://okdata.online/zh/apis/zhihu/hot_searches/list/) (`zhihu.list.hot_searches`): $0.022/次 · 每页约 30 条榜单
- [Craigslist 搜索联想词](https://okdata.online/zh/apis/craigslist/suggestions/list/) (`craigslist.list.search_suggestions`): $0.0025/次 · 每页约 12 条榜单
- [YouTube 热门游戏](https://okdata.online/zh/apis/youtube/games/trending/) (`youtube.trending.games`): $0.06/次 · 每页约 50 条榜单
- [淘宝热搜词](https://okdata.online/zh/apis/taobao/trends/list/) (`taobao.list.trends`): $0.007/次 · 每页约 10 条榜单
- [1688 热搜词](https://okdata.online/zh/apis/alibaba_1688/trends/list/) (`alibaba_1688.list.trends`): $0.007/次 · 每页约 10 条榜单
- [1688 搜索联想词](https://okdata.online/zh/apis/alibaba_1688/suggestions/list/) (`alibaba_1688.list.search_suggestions`): $0.012/次 · 每页约 14 条榜单
- [京东搜索联想词](https://okdata.online/zh/apis/jd/suggestions/list/) (`jd.list.search_suggestions`): $0.007/次 · 每页约 13 条榜单
- [闲鱼热搜词](https://okdata.online/zh/apis/xianyu/trends/list/) (`xianyu.list.trends`): $0.0025/次 · 每页约 10 条榜单
- [闲鱼搜索联想词](https://okdata.online/zh/apis/xianyu/suggestions/list/) (`xianyu.list.search_suggestions`): $0.007/次 · 每页约 10 条榜单
- [亚马逊搜索联想词](https://okdata.online/zh/apis/amazon/suggestions/list/) (`amazon.list.search_suggestions`): $0.0025/次 · 每页约 10 条榜单
- [Walmart 搜索联想词](https://okdata.online/zh/apis/walmart/suggestions/list/) (`walmart.list.search_suggestions`): $0.0025/次 · 每页约 10 条榜单
- [Shopee 搜索联想词](https://okdata.online/zh/apis/shopee/suggestions/list/) (`shopee.list.search_suggestions`): $0.0025/次 · 每页约 10 条榜单
- [eBay 搜索联想词](https://okdata.online/zh/apis/ebay/suggestions/list/) (`ebay.list.search_suggestions`): $0.007/次 · 每页约 10 条榜单
- [Tokopedia 搜索联想词](https://okdata.online/zh/apis/tokopedia/suggestions/list/) (`tokopedia.list.search_suggestions`): $0.007/次 · 每页约 10 条榜单
- [App Store 搜索联想词](https://okdata.online/zh/apis/app_store/suggestions/list/) (`app_store.list.search_suggestions`): $0.016/次 · 每页约 10 条榜单
- [爱奇艺热搜词](https://okdata.online/zh/apis/iqiyi/trends/list/) (`iqiyi.list.trends`): $0.007/次 · 每页约 20 条榜单
- [Threads 搜索联想词](https://okdata.online/zh/apis/threads/suggestions/list/) (`threads.list.search_suggestions`): $0.0025/次 · 每页约 10 条榜单
- [Google Play 搜索联想词](https://okdata.online/zh/apis/google_play/suggestions/list/) (`google_play.list.search_suggestions`): $0.016/次 · 每页约 5 条榜单
- [Naver 搜索联想词](https://okdata.online/zh/apis/naver/suggestions/list/) (`naver.list.search_suggestions`): $0.0035/次 · 每页约 10 条榜单
- [Google 地图搜索联想词](https://okdata.online/zh/apis/google/maps/suggestions/list/) (`google.list.maps_suggestions`): $0.0025/次 · 每页约 5 条榜单
- [微博今日热搜](https://okdata.online/zh/apis/weibo/trends/today/list/) (`weibo.list.today_trends`): $0.0025/次 · 每页约 50 条榜单
- [小红书热搜榜](https://okdata.online/zh/apis/xiaohongshu/hot_searches/list/) (`xiaohongshu.list.hot_searches`): $0.012/次 · 每页约 20 条榜单
