网页版：https://okdata.online/zh/answers/douyin-video-play-count/

# 能通过 API 获取抖音视频的播放量吗？

> 能：抖音视频播放量接口按 ID 或链接返回任意公开视频此刻的播放、点赞和分享数。其他抖音接口为什么不带播放量，批量查要花多少钱。

**简短回答：**能，别人的视频也行。okdata 的抖音视频播放量接口按视频 ID 或链接返回这条视频此刻的播放、点赞和分享数，一条 $0.0025。视频详情、搜索和作品列表这些接口不带播放量（metrics.views 为 null，meta.unavailable 写明原因），要播放量就对每条视频再调一次播放量接口。

可以。抖音在网页和 App 上不展示别人视频的播放数，但 [抖音视频播放量](/zh/apis/douyin/videos/metrics/) 接口能按视频 ID 或分享链接取到这条视频此刻的数字，一条 $0.0025。

## 播放量接口返回什么

- `metrics.views`：播放数；
- `metrics.likes`、`metrics.shares`：点赞和分享；
- `published_at`：由视频 ID 推算出的时间，误差在一分钟以内。这是作品上传的时间：定时发布的作品，实际发布会更晚，要按发布时间排就用作品列表里的 `published_at`。

它只返回这几个数字，不返回标题、作者、封面。需要这些信息就配合 [视频详情](/zh/apis/douyin/videos/get/) 一起用。数字是调用那一刻的值；要看播放量怎么涨，就定时多查几次，每次按一条计费。少数视频抖音不给播放数时，`metrics.views` 是 null，`meta.unavailable` 会写明原因，不会给一个误导人的 0。

## 其他抖音接口为什么没有播放量

[视频详情](/zh/apis/douyin/videos/get/)、[视频搜索](/zh/apis/douyin/videos/search/) 和 [账号作品列表](/zh/apis/douyin/users/videos/list/) 用的是抖音展示给普通用户的数据，里面有点赞、评论、分享、收藏，没有播放：

- `metrics.likes`、`metrics.comments`、`metrics.shares`、`metrics.favorites`（收藏）；
- `metrics.views` 为 null，`meta.unavailable` 里写着 `"metrics.views": "platform"`。

所以常见做法是：先用搜索或作品列表找到视频，再对要看的那些逐条查播放量。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 查 200 条视频的播放量 | 200 | $0.50 |
| 关键词搜出 200 条视频 | 搜索 10 页 | $0.22 |
| 一个账号最近 200 条作品 | 作品列表约 20 条一页 | 每页 $0.0025 |

## 示例

```bash
curl -G "https://api.okdata.online/v1/douyin/metrics/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.douyin.com/video/7706732036270132480'
```

`id` 和 `url` 二选一。视频不存在或已删除时返回 `not_found`。

## 拿到播放量以后

- **播放互动比**：点赞 ÷ 播放，比单看点赞更能说明内容有没有打中人；
- **涨速**：同一条视频隔几个小时查一次，看播放量的增量；
- **完播率、观众画像**：这些只有作者自己的创作者中心，以及面向广告主的巨量星图里有，公开接口拿不到。

要在很多账号之间比较内容，可以参考 [竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/) `douyin.videos.metrics`：$0.0025/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音博主的全部作品数据怎么导出？](https://okdata.online/zh/answers/douyin-creator-all-videos/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [抖音爬虫的签名又失效了，是继续修还是换数据接口？](https://okdata.online/zh/answers/douyin-scraper-broke-signature/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/linwenqiang/ai-workbench-3/issues/13
- https://github.com/Optima-Partner/sibada-feedback/issues/29

更新于 2026-11-12
