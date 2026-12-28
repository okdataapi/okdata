网页版：https://okdata.online/zh/answers/wechat-channels-export-comments/

# 视频号视频的评论怎么批量导出？

> 把视频号视频下的一级评论和楼中楼回复导成表格，带点赞数、回复数和时间。要用哪种作品 ID、怎么翻页、怎么展开回复，以及每条视频要花多少钱。

**简短回答：**把视频的数字作品 ID 传给 okdata 的视频号作品评论，一页约 25 条一级评论，$0.022 一次；要看楼中楼，再把评论 ID 和作品 ID 一起交给视频号评论回复，每页 $0.022。一条视频读 4 页评论、展开 5 条热评的回复，共 $0.198。

视频号的评论只能在手机上一条条翻，没有导出入口，也没有网页可以复制。品牌想知道观众在视频下面说了什么，比如新品口碑、投诉、提到了哪些竞品，通常的做法是把评论拉成一张表再分析。评论接口按数字作品 ID 分页返回一级评论，每条带点赞数和回复数；回复多的评论再单独展开。

## 调用步骤

1. **拿到数字作品 ID。** 评论接口只认一长串数字的作品 ID，比如 `15052232991067605751`。手上是分享链接，就用 `url=` 调一次[视频号作品详情](/zh/apis/wechat_channels/videos/get/)；从搜索来的是 `export/` 开头的 ID，也先交给作品详情换成数字 ID。[账号作品列表](/zh/apis/wechat_channels/users/videos/list/)里的 `id` 本身就是数字 ID。
2. **一页页读评论。** 调[视频号作品评论](/zh/apis/wechat_channels/videos/comments/list/)，每条有评论 `id`、`text`、`likes`、`replies`（回复数）和 `published_at`。把 `page.next_cursor` 作为 `cursor` 传回去，`page.has_more` 为 false 时停。
3. **展开回复。** 对 `replies` 大于 0 且值得看的评论，调[视频号评论回复](/zh/apis/wechat_channels/comments/replies/list/)，`id` 填评论 ID，`post_id` 填作品 ID。每条回复的 `parent_id` 就是它所属的评论，合表时按它挂回去。

## 实测示例

2026 年 11 月 20 日读了瑞幸咖啡官方账号 11 月 11 日发的一条视频，作品详情显示有 144 条评论。第一页返回 25 条一级评论，`has_more` 为 true。点赞最多的一条：

```json
{
  "id": "15052256239526943412",
  "post_id": "15052232991067605751",
  "parent_id": null,
  "text": "这有啥厉害的[捂脸]",
  "published_at": "2026-11-11T03:46:12.000Z",
  "likes": 758,
  "replies": 12
}
```

展开它的回复，第一页回来 10 条，`has_more` 仍是 true，要再翻一页才拿全 12 条。这次 25 条评论和 10 条回复的 `ip_location` 都是空的。

## 费用

| 一条视频的做法 | 调用次数 | 费用 |
|---|---|---|
| 只读第一页评论 | 1 | $0.022 |
| 读 4 页评论，展开 5 条热评 | 9 | $0.198 |
| 20 条视频，各读 4 页 | 80 | $1.76 |

大部分评论的回复数是 0，只展开回复多的那几条就够了。

## 注意事项

- **ID 类型别搞混。** `export/` 开头的搜索 ID 和 `v2_…@finder` 账号 ID 都不能直接拿来查评论，只认数字作品 ID。
- **排序不是严格按点赞。** 评论大体按热度排，但这次第二条是一条 0 赞的新评论。要按时间或点赞分析，拿全以后自己排。
- **每页条数会变。** 回复接口这次一页只回来 10 条，所以翻页看 `has_more`，不要按条数判断有没有拿完。
- **IP 属地可能是空的。** 想按地区统计的话，先抽一页看看这个字段有没有值。
- **表情是文字代码。** `[捂脸]`、`[破涕为笑]` 这类是微信表情的文本写法，做情感分析时可以单独处理。
- **评论者昵称属于个人信息。** 做口碑分析一般只需要正文、点赞和时间，昵称和头像能不存就不存。

## 相关

- 先找到要读的视频：[视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？](/zh/answers/wechat-channels-video-search-likes-comments/)
- 一个账号的全部视频：[怎么导出一个视频号博主的全部作品？](/zh/answers/wechat-channels-export-account-videos/)
- 带完整 Python 脚本的教程：[视频号评论采集](/zh/guides/wechat-channels-video-comments/)
- 把多个平台的评论汇总成结论：[口碑分析](/zh/solutions/word-of-mouth/)

## 用到的接口

- [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) `wechat_channels.videos.comments.list`：$0.022/次 · 每页约 25 条评论
- [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/) `wechat_channels.comments.replies.list`：$0.022/次 · 每页约 20 条评论
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`：$0.022/次

## 更多微信视频号内容

- [微信视频号 API](https://okdata.online/zh/apis/wechat_channels/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [视频号点赞过了 10 万就分不出高低，怎么比哪条视频更火？](https://okdata.online/zh/answers/wechat-channels-likes-100k-cap/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？](https://okdata.online/zh/answers/wechat-channels-video-search-likes-comments/)
- [视频号账号 ID（v2_…@finder）是什么，为什么 sph 开头的视频号 ID 用不了？](https://okdata.online/zh/answers/wechat-channels-finder-id/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [评论回复接口](https://okdata.online/zh/roles/comments-replies-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://developers.weixin.qq.com/community/develop/doc/00022af76888d050e3cf71d2256000
- https://developers.weixin.qq.com/community/develop/doc/000ee276f24f507e79517a51666400

更新于 2026-11-20
