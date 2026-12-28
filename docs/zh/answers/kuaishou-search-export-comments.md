网页版：https://okdata.online/zh/answers/kuaishou-search-export-comments/

# 快手视频怎么按关键词搜索，再把评论导出来？

> 按关键词搜快手视频，直接带播放、点赞、评论、转发和收藏数；挑出要看的视频，再把一级评论和回复导成表格。参数、实测返回和费用。

**简短回答：**用 okdata 的快手视频搜索按关键词查，每页约 10 条，$0.022 一次，结果里直接有播放、点赞、评论、转发和收藏数；再把 3x 开头的作品 ID 或链接交给快手作品评论，$0.0025 一页。搜 3 页、给其中 10 条视频各读 5 页评论，共 $0.191。

快手网页版能搜视频，但结果不能导出，评论也要一条条点开看。想知道一个品牌或话题在快手上的声量和观众反馈，可以分两步：先按关键词搜视频，结果里已经带播放量和互动数，按这些挑出值得看的视频；再把这些视频的评论拉下来。跟视频号不同，快手搜索结果本身就有播放量，不用逐条再查详情。

## 调用步骤

1. **搜视频。** 调[快手视频搜索](/zh/apis/kuaishou/videos/search/)，`query` 填关键词。`sort` 可选 `relevance`（默认）、`latest`、`popular`；`published_within` 可选 `day`、`week`、`month`；`duration` 可以只要 1 分钟内、1 到 5 分钟或 5 分钟以上的视频。每条结果有作品 `id`（3x 开头）、链接、文案、发布时间、作者，以及 `metrics` 里的播放、点赞、评论、转发和收藏数。翻页传 `page.next_cursor`。
2. **读评论。** 把作品 `id` 或 `www.kuaishou.com/short-video/…` 链接交给[快手作品评论](/zh/apis/kuaishou/videos/comments/list/)，每条评论有 `id`、`text`、`likes` 和 `published_at`。一直翻到 `page.has_more` 为 false。
3. **需要的话展开回复。** [快手评论回复](/zh/apis/kuaishou/comments/replies/list/)按评论 `id` 和作品 ID（`post_id`）返回楼中楼，每页 $0.0025。

## 实测示例

2026 年 11 月 20 日用“蜜雪冰城”搜了一页，这次回来 9 条，按综合排序，发布时间从 2022 年到 2026 年都有。其中一条：

```json
{
  "id": "3xvfvhyqt22238w",
  "url": "https://www.kuaishou.com/short-video/3xvfvhyqt22238w",
  "published_at": "2026-03-27T15:30:26.113Z",
  "metrics": { "views": 823765, "likes": 33869, "comments": 713, "shares": 3611, "favorites": 861, "reposts": 0 }
}
```

读它的评论，第一页回来 31 条，`has_more` 为 true，点赞最多的一条有 2652 个赞。31 条都没有 `replies`（回复数）和 `ip_location`，`meta.unavailable` 把回复数标为当前接口不提供。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 搜 1 页 | 1 | $0.022 |
| 1 条视频读 5 页评论 | 5 | $0.0125 |
| 搜 3 页，10 条视频各读 5 页评论 | 53 | $0.191 |

评论比搜索便宜得多，钱主要花在搜索上。关键词定得准一点，少翻几页搜索，比少读评论更省。

## 注意事项

- **每页条数不固定。** 评论的第一页条数多，常见 30 到 40 条（这次是 31 条），之后每页约 20 条；搜索这次只给了 9 条。判断有没有拿完只看 `has_more`。第一页里的精选评论可能在后面的页里再出现一次，按 `id` 去重。
- **评论顺序不是按时间。** 第一页里 3 月底和 6 月的评论混在一起。要按时间分析，拿全后按 `published_at` 排。
- **不知道哪些评论有回复。** 评论接口不返回回复数，想看楼中楼只能挑点赞高的评论去展开，空的会回来一个空页。
- **综合排序会翻出老视频。** 这次结果里有 2022 年的视频。只要近期的，加 `published_within=month` 或用 `sort=latest`。
- **短链先认 ID。** `v.kuaishou.com` 短链和作品 ID 的关系，见[快手作品 ID 是什么，v.kuaishou.com 短链怎么用？](/zh/answers/kuaishou-video-id-short-link/)
- **评论者昵称属于个人信息。** 做口碑分析留正文、点赞和时间就够了。

## 相关

- 用 Python 调快手接口的完整示例：[快手 API Python 教程](/zh/guides/kuaishou-api-python/)
- 抖音的同类做法：[怎么导出抖音视频评论做情感分析？](/zh/answers/douyin-export-comments-sentiment/)
- 把多个平台的评论汇总成结论：[口碑分析](/zh/solutions/word-of-mouth/)

## 用到的接口

- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) `kuaishou.videos.search`：$0.022/次 · 每页约 10 条视频
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/) `kuaishou.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/) `kuaishou.comments.replies.list`：$0.0025/次 · 每页约 20 条评论

## 更多快手内容

- [快手 API](https://okdata.online/zh/apis/kuaishou/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [人在海外，怎么拿快手达人和视频的数据？](https://okdata.online/zh/answers/kuaishou-data-outside-china-english/)
- [快手作品 ID 是什么，v.kuaishou.com 短链怎么用？](https://okdata.online/zh/answers/kuaishou-video-id-short-link/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [快手热榜怎么抓？有现成的接口吗？](https://okdata.online/zh/answers/kuaishou-hot-list-api/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [评论回复接口](https://okdata.online/zh/roles/comments-replies-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [快手热榜：今日榜单](https://okdata.online/zh/tools/hot-search/kuaishou/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://ask.csdn.net/questions/7463267

更新于 2026-11-20
