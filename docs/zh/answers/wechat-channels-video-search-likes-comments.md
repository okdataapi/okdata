网页版：https://okdata.online/zh/answers/wechat-channels-video-search-likes-comments/

# 视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？

> 按关键词搜视频号视频，再逐条拿点赞、评论、转发和收藏数，整理成表。为什么搜索结果里没有这些数、播放量为什么拿不到，以及花多少钱。

**简短回答：**用 okdata 的视频号视频搜索按关键词查，每页约 10 条，$0.095 一次；搜索结果只有描述、发布时间和账号名，点赞、评论、转发和收藏要把结果 ID 交给作品详情再查，每条 $0.022。搜一页再查 10 条详情共 $0.315。播放量视频号不对外公开，这个数拿不到。

视频号没有网页版，微信里“搜一搜”的结果也没法导出。按关键词查视频号视频要分两步：先搜，再把要留的视频逐条查详情。搜索只告诉你有哪些视频，带描述、发布时间和发布账号的名称；点赞、评论、转发和收藏数都在作品详情里。播放次数视频号不公开，两步都拿不到，比热度只能看这四个数。

## 调用步骤

1. 调[视频号视频搜索](/zh/apis/wechat_channels/videos/search/)，`query` 填你在搜一搜里会输入的词。`sort` 可选 `relevance`（默认）、`latest` 或 `popular`；只要近期的视频，`published_within` 填 `day`、`week` 或 `half_year`。每页约 10 条，要下一页就把 `page.next_cursor` 作为 `cursor` 传回去。
2. 每条结果的 `id` 是 `export/` 开头的临时 ID。把它原样交给[视频号作品详情](/zh/apis/wechat_channels/videos/get/)，返回数字作品 ID、发布账号的 `author.id`（`v2_…@finder` 格式），以及 `metrics.likes`、`metrics.comments`、`metrics.shares` 和 `metrics.favorites`。
3. 存数字作品 ID。它不会过期，以后读评论、复查数据都用它。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=瑞幸咖啡' \
  --data-urlencode 'view=compact'
```

## 实测示例

2026 年 11 月 20 日（北京时间）用“瑞幸咖啡”搜了一页，返回 10 条，按综合排序，最新的是前一天发的，最早的是 10 月 26 日。10 条的 `metrics.likes` 全是 null，搜索常常不带点赞数（这时 `meta.unavailable` 会列出它），`author.id` 全是空字符串。把其中官方账号那条交给作品详情，拿到的是：

```json
{
  "id": "15052232991067605751",
  "published_at": "2026-11-11T03:00:01.000Z",
  "author": { "id": "v2_0600…1940@finder", "name": "瑞幸咖啡" },
  "metrics": { "likes": 258, "comments": 144, "shares": 868, "favorites": 1208 }
}
```

返回的 `meta.unavailable` 里，`metrics.views` 标的是 `platform`，意思是平台本身不公开这个数。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 搜 1 页，不查详情 | 1 | $0.095 |
| 搜 1 页，10 条都查详情 | 11 | $0.315 |
| 一个词搜 5 页，50 条都查详情 | 55 | $1.575 |

先用描述和发布时间把不相关的筛掉，只给留下的视频查详情，花费能省一大半。

## 注意事项

- **没有播放量。** 视频号不公开播放次数，`metrics.views` 一直是 null。想比热度，就看点赞、转发和收藏。
- **搜索 ID 会过期。** `export/` 开头的 ID 只能当场用，拿到后尽快换成数字 ID，别存起来过几天再查。
- **账号名。** 搜一搜会把账号名里命中的词也标成高亮，API 已经去掉这些标记，`author.name` 是纯文本。重名账号很多，认人要看详情里的 `author.id`。
- **综合排序会混进旧视频。** 只看最近一周的，加 `published_within=week`；要按时间排，用 `sort=latest`。
- **数字是查询那一刻的。** 点赞和评论还会涨。之后复查用[视频号作品互动数据](/zh/apis/wechat_channels/videos/metrics/)，比作品详情便宜，每次 $0.022，但数字可能晚几个小时。

## 相关

- 接着读这些视频下的评论：[视频号视频的评论怎么批量导出？](/zh/answers/wechat-channels-export-comments/)
- 盯一个账号的全部作品：[怎么导出一个视频号博主的全部作品？](/zh/answers/wechat-channels-export-account-videos/)
- 两种账号 ID 的区别：[视频号账号 ID（v2_…@finder）是什么](/zh/answers/wechat-channels-finder-id/)
- 带完整 Python 代码的分步教程：[视频号评论采集](/zh/guides/wechat-channels-video-comments/)

## 用到的接口

- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`：$0.095/次 · 每页约 10 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`：$0.022/次

## 更多微信视频号内容

- [微信视频号 API](https://okdata.online/zh/apis/wechat_channels/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [视频号点赞过了 10 万就分不出高低，怎么比哪条视频更火？](https://okdata.online/zh/answers/wechat-channels-likes-100k-cap/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [视频号视频的评论怎么批量导出？](https://okdata.online/zh/answers/wechat-channels-export-comments/)
- [视频号账号 ID（v2_…@finder）是什么，为什么 sph 开头的视频号 ID 用不了？](https://okdata.online/zh/answers/wechat-channels-finder-id/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://developers.weixin.qq.com/community/develop/doc/0004a459594e60481fb20c1d461000
- https://developers.weixin.qq.com/community/develop/doc/0000ee9ad3cef06566301c61361000
- https://ask.csdn.net/questions/8161142

更新于 2026-11-20
