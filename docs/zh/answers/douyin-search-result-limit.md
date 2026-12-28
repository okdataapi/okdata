网页版：https://okdata.online/zh/answers/douyin-search-result-limit/

# 抖音一个关键词能搜出多少条视频？为什么翻到一两百条就停了？

> 抖音视频搜索每页只给 7 条左右，一个词翻到底大约 150 到 180 条。附「露营」三种排序翻到底的实跑结果、重叠情况，以及怎样把样本做大。

**简短回答：**一个关键词大约一两百条。我们用 okdata 把「露营」按三种排序各翻到底：最新发布 25 页 161 条、最多点赞 25 页 153 条，综合排序翻了 30 页拿到 174 条、还没到底但每页新增越来越少。三种排序合起来去重是 224 条。每页 $0.022，想要更多就拆关键词、换排序、按视频 ID 去重。

在抖音搜一个词，原以为能导出几千条视频，结果翻到一两百条就没有了，换别的工具也差不多。原因在抖音这边：每次搜索只给有限的结果。抖音不返回的，任何接口都拿不到。等到 `page.has_more` 变成 false，就是到底了。

## 「露营」三种排序翻到底

2026 年 12 月 9 日，我们用[抖音视频搜索](/zh/apis/douyin/videos/search/)搜「露营」，三种排序各一直翻页：

| 排序 | 翻了几页 | 返回条数 | 去重后 | 到底了吗 |
|---|---|---|---|---|
| 最新发布 `latest` | 25 | 175 | 161 | 是 |
| 最多点赞 `most_liked` | 25 | 179 | 153 | 是 |
| 综合排序 `relevance` | 30 | 212 | 174 | 没有，我们停在第 30 页 |
| 三种合并 | 80 | 566 | **224** | |

几点观察：

- **每页只有 7 条左右**，不是网页上看到的一屏几十条。翻 25 页才一百多条。
- **同一种排序也会重复。**综合排序 212 行里只有 174 条不同的视频，所以统计时要按视频 `id` 去重，不能数行数。
- **综合排序越往后新增越少。**前 12 页基本每页 7 条全新，第 13 页以后常常只有 2 到 5 条是之前没见过的。
- **换排序有用，但重叠很大。**三种排序都出现的视频有 100 条。合并后是 224 条，比单一排序最多的 174 条多 50 条左右。
- **「最新发布」并不只是最近的视频。**翻到底时已经排到 2022 年的视频，所以它不能代替持续监控。

## 想要更多怎么办

- **拆关键词。**「露营」拆成「露营装备」「露营 帐篷」「带娃露营」「冬季露营」，加地名、品牌名。每个词都有自己的结果，各能翻一两百条。
- **每个词跑两种排序。**`relevance` 和 `latest` 合起来已经能覆盖大部分，`most_liked` 再补一点。
- **按 `id` 去重。**
- **持续累积。**每天用 `latest` 翻前几页，新视频出来就收进来，一个月攒下的远比一次翻到底多。

## 花费

| 方案 | 调用次数 | 费用 |
|---|---|---|
| 1 个词 1 种排序翻到底 | 约 25 | $0.55 |
| 本页实跑：1 个词 3 种排序 | 80 | $1.76 |
| 10 个词 × 2 种排序 × 5 页 | 100 | $2.20 |
| 10 个词按最新，每天 1 页，30 天 | 300 | $6.60 |

## 示例

```bash
curl -s -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营" \
  --data-urlencode "sort=latest"
# 返回里有 page.next_cursor，作为 cursor 参数传回去就是下一页；page.has_more 为 false 就到底了
```

不想写代码，也可以先在[抖音搜索工具](/zh/tools/douyin-search/)里免费看结果。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [Douyin search crawler: scrolling the results page further brings up a captcha after about 30 scrolls (掘金)](https://juejin.cn/post/7514983928378228774) (读取于 2026-12-09)

这个问题出现过的地方（读取于 2026-11-12）：

- https://juejin.cn/post/7514983928378228774

更新于 2026-12-09
