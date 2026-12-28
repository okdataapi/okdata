网页版：https://okdata.online/zh/answers/douyin-live-room-data/

# 抖音直播间数据怎么拿：在线人数、点赞和带货榜主播

> 按直播间号或账号查抖音直播间此刻的在线人数和点赞，按关键词找正在播的直播间（带累计观看），按类目拿星图的直播带货达人榜。各接口返回什么、下播时返回什么、盯播要花多少钱。

**简短回答：**知道直播间号，用 okdata 的抖音直播间信息，$0.0025 一次，返回此刻是否在播、当前在线人数和点赞，累计观看和小黄车商品数只在部分结果里有；只知道账号，用抖音账号开播状态，$0.005 一次，在播时给直播间号、在线人数和主播粉丝数。要稳定拿到累计观看，用抖音直播搜索按关键词找正在播的直播间，每页 10 个，$0.075。找热门带货主播用抖音直播达人榜，一次 100 位，$0.007。小黄车里具体有哪些商品，这几个接口都不提供。

直播间的数据分两类，接口也分开。一类是某个直播间此刻的状态：在不在播、多少人在线、点赞多少，有的结果里还有来过多少人、小黄车挂了几个商品，适合盯竞品的直播。另一类是榜单：某个类目里昨天、上周或上个月卖得最好的主播是谁，适合找人和看行业。直播间的数据都是查询那一刻的快照，想要一场直播的在线人数曲线，得自己定时去查。

## 调用步骤

1. **查直播间。** [抖音直播间信息](/zh/apis/douyin/live/rooms/get/)传直播间号或 `live.douyin.com/…` 链接，直播间号就是链接里那串数字，每场直播都不变。返回 `status`（`live` 或 `offline`）、标题、主播、开播时间，以及 `metrics` 里的 `viewers`（当前在线）和 `likes`。`total_viewers`（开播以来累计观看）和 `products`（小黄车商品数）只在部分结果里有，缺的时候 `meta.unavailable` 会列出来。
2. **按账号查。** 只有主播的抖音主页链接或 sec_uid（`MS4wLjAB` 开头）时，用[抖音账号开播状态](/zh/apis/douyin/live/users/get/)。在播时返回直播间号、标题、开播时间、当前在线人数和主播粉丝数，一般还带点赞，累计观看多数时候没有。
3. **按关键词找正在播的直播间。** [抖音直播搜索](/zh/apis/douyin/live/rooms/search/)列出此刻在播、和关键词相关的直播间，每页 10 个，$0.075 一页。每个直播间带当前在线、累计观看、点赞、开播时间和主播粉丝数，`ext` 里能看出开没开购物车。它不给直播间号（`id` 为空）；要接着盯某一个，拿 `host.id` 调账号开播状态。
4. **看榜单。** [抖音直播达人榜](/zh/apis/douyin/live/streamers/trending/)是星图发布的榜，`board` 默认 `sales`（带货榜），`category` 选类目（服装、美妆、休闲食品等 10 个），`period` 选 `day`、`week` 或 `month`。一次返回 100 位主播，带名次、昵称、粉丝数、类目、销售额区间 `gmv`、带货商品数和星图达人 ID。
5. **需要的话看主播近期表现。** 拿榜单里的星图达人 ID 调[抖音主播直播数据](/zh/apis/douyin/live/streamers/metrics/)，返回近 30 天或 90 天的直播场次，以及平均每场的观看次数、观看人数、平均和最高同时在线、观众停留秒数和互动率；带货主播还有销售额、GPM 和商品均价的区间，以及商品数。每次 $0.06。

## 实测示例

2026 年 11 月 20 日凌晨拉了休闲食品类的带货日榜，100 位，前 6 名的销售额区间都是 20 万到 200 万元。第 2 名：

```json
{
  "rank": 2,
  "name": "（昵称已隐去）",
  "followers": 16526588,
  "category": "休闲食品",
  "gmv": { "min": 200000, "max": 2000000 },
  "products": 6,
  "id": "6819657623923589127"
}
```

100 位主播的 `room_id` 都是空的，`meta.unavailable` 标为 `platform`，所以没法直接从榜单跳到直播间。同一时间查了东方甄选的直播间（80017709309），当时是凌晨两点半，没在播：

```json
{ "id": "80017709309", "status": "offline", "title": "美好生活，尽在东方甄选~", "host": { "name": "东方甄选" },
  "metrics": { "viewers": null, "total_viewers": null, "likes": null, "products": null } }
```

下播状态下只有标题和主播信息，在线人数这些都是 null。要拿到数字，得在开播期间查。

2026 年 12 月 22 日，我们把当天默认榜（带货榜，服装类目）第 1 名的星图达人 ID 传给主播直播数据，看近 30 天：直播 9 场；平均每场观看 4,773,461 次、1,200,583 人，平均同时在线 17,305，最高 35,647，观众平均停留 399 秒；商品 1,064 个。场均销售额返回的是没有上限的区间 `{ "min": 100000000, "max": null }`。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 查 1 个直播间 1 次 | 1 | $0.0025 |
| 盯 20 个直播间，每 10 分钟查一次，播 4 小时 | 480 | $1.20 |
| 按一个关键词找正在播的直播间，翻 3 页（30 个） | 3 | $0.225 |
| 10 个类目的带货日榜，每天一次 | 10 | $0.07 |
| 1 张榜，再看前 10 位的近 30 天数据 | 11 | $0.607 |

直播间信息本身就能看出在不在播。盯播时先每半小时查一次，确认开播了再调高频率，比全天高频查便宜得多。调高也不用密过 5 分钟一次，读数本身最长约 5 分钟才变。

## 注意事项

- **没有商品清单。** 小黄车里具体是哪些商品、价格和销量，这几个接口不提供；商品数 `products` 也只在部分结果里有。
- **只有快照，没有历史。** 一场直播的在线人数曲线、峰值，要自己定时查、自己存。
- **读数可能几分钟不变。** 同一个直播间的读数最长可能保持约 5 分钟，间隔更短的两次查询可能拿到一样的数字。
- **销售额是区间。** 榜单里的 `gmv`、主播数据里的 `avg_gmv` 和 `gpm` 都是星图给的区间，不是精确成交额；最高一档没有上限（`max` 为 null）。
- **榜单有几分钟延迟。** 榜单是最多 5 分钟前的共享快照，日榜默认是前一天的。
- **榜单 ID 是星图的。** 星图达人 ID 不是抖音账号 ID，要查某位上榜主播的直播间，还得另外拿到他的主页或直播间链接。
- **观众信息不提供。** 观众名单、礼物、弹幕和粉丝团都不在返回里。

## 相关

- 直播带货的商品和评价：[抖音电商（抖店）的商品和评价数据怎么拿？](/zh/answers/douyin-shop-products-reviews/)
- 星图达人报价：[怎么批量查抖音星图达人报价？](/zh/answers/xingtu-creator-rates-bulk/)
- 每天盯竞品账号：[怎么每天跟踪竞品的抖音账号？](/zh/answers/douyin-competitor-account-tracking/)
- 找达人：[找博主](/zh/solutions/creator-discovery/)

## 用到的接口

- [抖音直播间信息](https://okdata.online/zh/apis/douyin/live/rooms/get/) `douyin.live.rooms.get`：$0.0025/次
- [抖音账号开播状态](https://okdata.online/zh/apis/douyin/live/users/get/) `douyin.live.users.get`：$0.005/次
- [抖音直播搜索](https://okdata.online/zh/apis/douyin/live/rooms/search/) `douyin.live.rooms.search`：$0.075/次 · 每页约 10 条结果
- [抖音直播达人榜](https://okdata.online/zh/apis/douyin/live/streamers/trending/) `douyin.live.streamers.trending`：$0.007/次 · 每页约 100 条结果
- [抖音主播直播数据](https://okdata.online/zh/apis/douyin/live/streamers/metrics/) `douyin.live.streamers.metrics`：$0.06/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音博主的全部作品数据怎么导出？](https://okdata.online/zh/answers/douyin-creator-all-videos/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://ask.csdn.net/questions/8113525
- https://www.zhihu.com/question/525769591

更新于 2026-12-28
