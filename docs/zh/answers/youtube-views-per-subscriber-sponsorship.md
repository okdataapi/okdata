网页版：https://okdata.online/zh/answers/youtube-views-per-subscriber-sponsorship/

# 找 YouTube 博主合作前，怎么看他的订阅者现在还看不看新视频？

> 订阅数是频道攒了很多年的数字。用最近 12 条视频的播放中位数除以订阅数，才能看出现在有多少人在看。附 6 个大型科技频道的实跑数字、日期陷阱和花费。

**简短回答：**取频道订阅数和最近 12 条视频，算播放中位数，再除以订阅数。我们 2026 年 12 月实跑 6 个大型科技频道，每百订阅对应的新视频播放从 4.7 到 50.1 不等：2570 万订阅的频道，新视频播放中位数和 368 万订阅的频道差不多。用 okdata 查一个频道是 $0.0675，不用开 Google Cloud 项目，也没有配额限制。

做出海品牌找 YouTube 博主，报价单一般先看订阅数。可订阅数是频道这些年累计的关注（扣掉注销和垃圾账号），对外显示的还是缩写后的数字，它说明不了现在还有多少人在看。最直接的办法，是拿最近视频的实际播放去对照这个数字。

## 怎么查

1. 用 [YouTube 频道信息](/zh/apis/youtube/channels/get/) 取订阅数；
2. 用 [频道视频列表](/zh/apis/youtube/channels/videos/list/) 拿最近的视频，再用 [YouTube 视频详情](/zh/apis/youtube/videos/get/) 读每条的播放、点赞和发布时间；
3. 取最近 12 条播放的**中位数**（一条爆款不会把结果带偏），除以订阅数。

## 6 个科技频道的实际结果

2026 年 12 月 8 日，用开源的 [youtube-channel-monitor](https://github.com/okdataapi/youtube-channel-monitor) 跑了一次：

| 频道 | 订阅 | 最近 12 条播放中位数 | 每百订阅播放 | 每千播放点赞 |
|---|---|---|---|---|
| Unbox Therapy | 2570 万 | 120 万 | 4.7 | 3.1 |
| Linus Tech Tips | 1690 万 | 108 万 | 6.4 | 15.5 |
| Dave2D | 368 万 | 119 万 | 32.4 | 14.1 |
| MKBHD | 2150 万 | 787 万 | 36.6 | 15.0 |
| Mrwhosetheboss | 2320 万 | 1131 万 | 48.8 | 11.1 |
| JerryRigEverything | 1040 万 | 521 万 | 50.1 | 15.4 |

订阅最多的频道，新视频播放和订阅只有它七分之一的频道差不多；它的点赞率也明显偏低，每千播放 3.1 个赞，其他几个都在 11 到 15.5 之间。

## 小心日期

「最近 12 条」在不同频道覆盖的时间差很多：Linus Tech Tips 这 12 条是 11 月 30 日到 12 月 7 日发的，多数才几天、播放还在涨；Dave2D 的要追到 6 月，攒了几个月播放。比较之前先看 `published_at` 的范围，或者只比同样「年龄」的视频。每天跑一次、把结果追加进表格，就能看每条视频第 7 天的播放。

## 花费

| 查什么 | 调用次数 | 费用 |
|---|---|---|
| 1 个频道、最近 12 条 | 14 | $0.0675 |
| 20 个候选频道 | 280 | $1.35 |

## 示例

```bash
curl -s -G "https://api.okdata.online/v1/youtube/list/channel_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=@JerryRigEverything"
```

## 用到的接口

- [YouTube 频道资料](https://okdata.online/zh/apis/youtube/channels/get/) `youtube.channels.get`：$0.005/次
- [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [有没有不受每天搜索次数限制的 YouTube 搜索 API？能只搜某一个频道吗？](https://okdata.online/zh/answers/youtube-video-search-api/)
- [怎么用 API 查 YouTube 频道的订阅数和频道数据？](https://okdata.online/zh/answers/youtube-channel-subscriber-count-api/)
- [按千次播放给剪辑手结算，怎么统计 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的播放量？](https://okdata.online/zh/answers/clipper-payout-view-tracking/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

- [Check your YouTube subscriber count: the public count is shortened, and spam and closed accounts are removed from it (YouTube Help)](https://support.google.com/youtube/answer/6051134) (读取于 2026-12-09)

这个问题出现过的地方（读取于 2026-12-09）：

- https://support.google.com/youtube/answer/6051134

更新于 2026-12-09
