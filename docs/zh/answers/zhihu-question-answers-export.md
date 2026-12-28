网页版：https://okdata.online/zh/answers/zhihu-question-answers-export/

# 知乎一个问题下的回答怎么批量导出？能拿到全部吗？

> 按问题链接导出知乎回答的全文、赞同、评论和收藏数，再用问题详情拿浏览量和回答总数。怎么翻页拿全部回答、cursor 能用多久、要花多少钱。

**简短回答：**okdata 的知乎问题回答接口按问题 ID 或链接返回问题下的回答，按知乎的排序每页 20 条，带全文、赞同、评论和收藏数，每页 $0.0025；用 cursor 往下翻就能拿全部，cursor 只有 10 分钟有效，要一口气翻完。问题的浏览量、回答总数和关注数用知乎问题详情查，$0.0025 一次。一个有 222 个回答的问题全部导出共 $0.0325（13 次调用）。

先说结论：回答按知乎默认排序返回，每次 20 条，带全文和互动数据，一页页翻下去能拿到全部。如果你要的是一个问题下有代表性的观点，用来做竞品口碑、选题或者整理成 AI 能读的资料，第一页往往已经够用；要完整导出就接着翻。问题本身有多少回答、多少浏览，用问题详情单独查，这样你知道大概要翻几页。

## 调用步骤

1. **拿问题 ID。** 问题链接 `zhihu.com/question/350733202` 里的数字就是 ID，回答链接 `…/question/350733202/answer/…` 也能直接用。没有现成链接，先用[知乎内容搜索](/zh/apis/zhihu/posts/search/)按关键词搜，`type=answer` 只要回答，每条结果的 `url` 里有问题 ID。
2. **查问题详情。** [知乎问题详情](/zh/apis/zhihu/questions/get/)返回标题、提问时间、浏览量 `metrics.views`，以及 `ext.answers`（回答数）、`ext.followers`（关注数）和 `ext.topics`（话题）。
3. **导出回答。** [知乎问题回答](/zh/apis/zhihu/questions/answers/list/)传问题 ID 或链接，每页返回 20 个回答，每条有回答 ID、链接、正文、发布时间，以及 `metrics` 里的赞同 `likes`、评论 `comments`、收藏 `favorites`。要完整正文，加 `view=standard`。要下一页，把 `page.next_cursor` 作为 `cursor` 传回；`page.has_more` 为 false 时就翻完了。

```bash
curl -G "https://api.okdata.online/v1/zhihu/list/question_answers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.zhihu.com/question/350733202' \
  --data-urlencode 'view=standard'
```

## 实测示例

2026 年 11 月 20 日先搜了“咖啡机推荐”，从结果里挑了“为什么不建议买一千左右的咖啡机?”这个问题（ID 350733202）。问题详情显示它 2019 年 10 月提出，浏览 1328090 次，222 个回答，365 人关注。回答接口第一页回来 20 条。其中一条：

```json
{
  "id": "2026551049",
  "url": "https://www.zhihu.com/question/350733202/answer/2026551049",
  "published_at": "2021-07-29T03:56:39.000Z",
  "metrics": { "likes": 179, "comments": 108, "favorites": 235 }
}
```

20 条的顺序既不是按时间也不是按赞同数，是知乎自己的排序。用默认的 `compact` 视图时，长回答的正文在 500 字处被截断。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 1 个问题：详情加前 20 个回答 | 2 | $0.005 |
| 1 个有 222 个回答的问题：详情加全部回答 | 13 | $0.0325 |
| 1 个关键词搜 5 页，找问题 | 5 | $0.0125 |
| 100 个问题：详情加各自前 20 个回答 | 200 | $0.50 |

## 拿全部回答

往下翻就行：每次调用返回接下来的 20 条和新的 `page.next_cursor`，直到 `page.has_more` 为 false。这个接口的 cursor 只有 10 分钟有效，不是大多数接口的 24 小时，因为知乎只在很短时间内保留一个问题下回答的翻页状态。所以要在一次运行里连续翻完；cursor 放久了会返回 `cursor_expired`，只能从第一页重新开始。每页是一次 $0.0025 的调用，222 个回答要 12 次。

## 注意事项

- **回答没有浏览量。** 知乎不公开单条回答的浏览量，`metrics.views` 是 null；问题级别的浏览量在问题详情里有。
- **正文要用 `standard` 视图。** `compact` 会把长文本截到 500 字，做语料或情感分析时记得换。
- **回答者信息按需存。** 做内容分析一般用不到昵称和主页，能不存就不存。
- **回答下的评论另查。** [知乎回答评论](/zh/apis/zhihu/answers/comments/list/)按回答 ID 分页返回一级评论，每页 $0.0025。

## 相关

- 按关键词找知乎内容：[知乎内容搜索](/zh/apis/zhihu/posts/search/)
- 用大模型从回答和评论里提炼观点：[怎么用大模型从抖音、小红书评论里提炼用户痛点？](/zh/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- 从评论和回答里找用户痛点：[口碑分析](/zh/solutions/word-of-mouth/)

## 用到的接口

- [知乎问题回答](https://okdata.online/zh/apis/zhihu/questions/answers/list/) `zhihu.questions.answers.list`：$0.0025/次 · 每页约 20 条帖子
- [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/) `zhihu.questions.get`：$0.0025/次
- [知乎内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/) `zhihu.posts.search`：$0.0025/次 · 每页约 20 条帖子

## 更多知乎内容

- [知乎 API](https://okdata.online/zh/apis/zhihu/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [知乎热榜有接口吗？怎么定时抓下来？](https://okdata.online/zh/answers/zhihu-hot-list-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [知乎热榜：今日榜单](https://okdata.online/zh/tools/hot-search/zhihu/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://www.zhihu.com/question/532925796
- https://www.zhihu.com/question/310373633

更新于 2026-11-20
