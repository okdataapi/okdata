网页版：https://okdata.online/zh/answers/wechat-channels-likes-100k-cap/

# 视频号点赞过了 10 万就分不出高低，怎么比哪条视频更火？

> 视频号的点赞和收藏过了 10 万，接口给的都是 100002，排不出先后；转发是精确数。附「灌香肠」最热 10 条的实跑数据、该比什么，以及花费。

**简短回答：**按转发比。点赞和收藏过了 10 万，接口给的都是 100002，只能看出「10 万以上」；转发是精确数。2026 年 12 月 10 日用 okdata 在视频号搜「灌香肠」，最热的 10 条里 9 条点赞是 100002、8 条收藏也是 100002，转发则从 169,576 到 885,060 各不相同。搜一页再逐条取详情，10 条共 $0.315。

做视频号选题，很多人习惯按点赞排。可一到爆款这一档，点赞就不管用了：过了 10 万，接口返回的点赞和收藏都是 100002，只能看出「10 万以上」。能拉开差距的是转发，而视频号本来就是靠转发传开的：看完顺手转进群里、发给家里人。

## 「灌香肠」最热的 10 条

2026 年 12 月 10 日，我们用[视频号视频搜索](/zh/apis/wechat_channels/videos/search/)按「最热」（`popular`）搜「灌香肠」，再用[视频号作品详情](/zh/apis/wechat_channels/videos/get/)逐条取互动数，按转发排：

| 发布日期 | 转发 | 点赞 | 收藏 | 评论 |
|---|---|---|---|---|
| 2024-06-19 | 885,060 | 100,002 | 100,002 | 11,053 |
| 2024-09-07 | 717,929 | 100,002 | 100,002 | 14,602 |
| 2024-11-17 | 667,823 | 100,002 | 100,002 | 7,937 |
| 2024-06-08 | 523,468 | 100,002 | 100,002 | 7,015 |
| 2024-11-29 | 440,263 | 100,002 | 100,002 | 4,849 |
| 2024-07-31 | 343,325 | 100,002 | 100,002 | 3,385 |
| 2021-10-31 | 337,275 | 100,002 | 100,002 | 1,341 |
| 2025-12-05 | 237,112 | 96,502 | 73,802 | 2,065 |
| 2024-06-13 | 172,897 | 100,002 | 100,002 | 3,499 |
| 2025-08-27 | 169,576 | 100,002 | 92,202 | 4,722 |

几点观察：

- **点赞排不出先后。**10 条里 9 条点赞都是 100002，到顶了：可能是 10 万出头，也可能是 300 万。收藏也有 8 条停在 100002。
- **转发是精确数，前后差了 5 倍**，从 169,576 到 885,060，前 10 名的先后只能靠它排。
- **转发远多于评论。**10 条加起来转发 4,494,728 次、评论 60,468 条，平均每条评论对应 74 次转发。同一个词在抖音按点赞排，第一页 7 条是每条评论对应 9.8 次转发，转发最多的一条是 204,441。
- **老视频照样上榜，重发也能再火。**这 10 条从 2021 年排到 2025 年。同一个号把同一段文案一字不差发了 3 遍（2024-11-17、2024-11-29、2025-12-05），3 遍都进了前 10，转发合计 1,345,198。

## 那该比什么

- **先按转发排。**点赞和收藏留作后面几列，100002 当成「10 万以上」而不是一个数，别拿去算平均；可以加一列标记 `likes >= 100000`。
- **10 万以下的点赞还能用来比。**
- **评论放最后看。**视频号的观众大多转发、不留言。
- **没有播放量。**视频号不公开播放数，哪个接口都拿不到。
- **想知道哪条还在被转，就定时重读。**[视频号作品互动数据](/zh/apis/wechat_channels/videos/metrics/)比作品详情便宜，数字可能是几小时前的。

## 示例

```bash
# 1. 搜索：每页约 10 条，给 export/… 开头的 ID，还没有互动数
curl -s -G "https://api.okdata.online/v1/wechat_channels/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=灌香肠" --data-urlencode "sort=popular"
# 2. 把每条 data.items[].id 传给作品详情，拿点赞、评论、转发和收藏
curl -s -G "https://api.okdata.online/v1/wechat_channels/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=export/…"
```

拿到后按 `metrics.shares` 排序，`metrics.likes` 到了 10 万的行单独标出来。搜索给的 ID 会过期，搜完尽快取详情。

## 花费

| 做法 | 调用次数 | 花费 |
|---|---|---|
| 一个词，前 10 条带互动数 | 11 | $0.315 |
| 5 个词各取前 10 条，每周一次、跑 4 周 | 220 | $6.30 |
| 盯 10 条已知视频，每天重读一次、30 天 | 300 | $6.60 |

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`：$0.095/次 · 每页约 10 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`：$0.022/次
- [视频号作品互动数据](https://okdata.online/zh/apis/wechat_channels/videos/metrics/) `wechat_channels.videos.metrics`：$0.022/次

## 更多微信视频号内容

- [微信视频号 API](https://okdata.online/zh/apis/wechat_channels/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？](https://okdata.online/zh/answers/wechat-channels-video-search-likes-comments/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [视频号视频的评论怎么批量导出？](https://okdata.online/zh/answers/wechat-channels-export-comments/)
- [视频号账号 ID（v2_…@finder）是什么，为什么 sph 开头的视频号 ID 用不了？](https://okdata.online/zh/answers/wechat-channels-finder-id/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [内容数据接口](https://okdata.online/zh/roles/posts-metrics/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-10）：

- https://www.36kr.com/p/1191584935266825
- https://www.woshipm.com/?p=4432247

更新于 2026-12-10
