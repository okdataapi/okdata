网页版：https://okdata.online/zh/answers/china-trending-topics-how-long/

# 热搜能挂多久？微博、抖音、小红书热点的寿命对比

> 五个热榜各 14 天的每日存档：微博、抖音、B站、快手、小红书的热点有多少能留到第二天，对追热点的时间安排意味着什么。

**简短回答：**多数撑不过一天，小红书例外。okdata 每天给五个热榜各存一份，最近 14 份里，微博 699 个词条，相邻两天一条都没重合；快手平均每天留下 1 条、抖音 5 条、B站 10 条（每天约 50 条），小红书每天约 18 条，能留下三分之一。五个榜各读一次一共 $0.045。

追热点最怕的是：今天看到一个热搜，花一天做好内容，第二天发出去已经没人搜了。不同平台的热点能活多久，差别很大。

## 怎么算的

开源仓库 [china-trends](https://github.com/okdataapi/china-trends) 每天把各个热榜存一份 CSV。我们取了每个榜最近 14 份，相邻两天两两比，数有多少词条两天都在。

| 榜单 | 每份条数 | 第二天还在（平均） |
|---|---|---|
| 微博 | 约 50 | 0 |
| 快手 | 约 50 | 1 |
| 抖音 | 约 50 | 5 |
| B站 | 约 50 | 10 |
| 小红书 | 约 18 | 6 |

微博这 14 份是 2026 年 11 月 22 日到 12 月 5 日，一共 699 个不同词条，13 组相邻两天，一条重合都没有。唯一上过两次的是「罗小黑战记」，两次隔了 12 天。

小红书上挂得最久的是「冬季车窗起雾正确除雾方法」和「和好朋友出来玩没必要太正常」，都在 11 月 17 日到 22 日的 6 份存档里出现过。

口径说明：每个榜每天只存最后一次读取的结果，「第二天还在」是指第二天那份存档里还有，不代表全天都在榜上。

## 对追热点的意思

- **微博**：当天追，不然就别追了，热搜第二天基本全换；
- **抖音、快手**：也很快，抖音少数手势舞挑战之类能挂两三天，快手几乎不留；
- **B站**：游戏、动漫相关的词更持久，大约五分之一会留到第二天；
- **小红书**：实用技巧、生活话题能挂好几天，有时间认真做一篇。

## 自己拉这些榜

| 榜单 | 接口 | 价格 |
|---|---|---|
| 微博热搜 | [微博热搜](/zh/apis/weibo/trends/list/) | $0.0025 |
| 抖音热榜 | [抖音热榜](/zh/apis/douyin/trends/list/) | $0.0025 |
| 小红书热点 | [小红书热点](/zh/apis/xiaohongshu/trends/list/) | $0.035 |
| B站热搜 | [B站热搜](/zh/apis/bilibili/trends/list/) | $0.0025 |
| 快手热榜 | [快手热榜](/zh/apis/kuaishou/trends/list/) | $0.0025 |

五个榜每小时各读一次，一天一共 $1.08。每天一份就够的话，china-trends 里的 CSV 可以直接下载；也可以直接看我们的[热榜页面](/zh/tools/hot-search/)。

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) `bilibili.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/) `kuaishou.trends.list`：$0.0025/次 · 每页约 51 条榜单

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [一个话题能在微博热搜停留多久？与小红书、抖音相比如何？](https://okdata.online/zh/answers/weibo-hot-search-one-day-topics/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-07）：

- https://github.com/okdataapi/china-trends

更新于 2026-12-07
