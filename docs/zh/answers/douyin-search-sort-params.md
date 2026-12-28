网页版：https://okdata.online/zh/answers/douyin-search-sort-params/

# 抖音视频搜索的几种排序分别返回什么？

> 抖音视频搜索的 relevance、latest、most_liked 分别对应 App 里的综合排序、最新发布和最多点赞，published_within 还能只要一天、一周或半年内发布的。每种返回什么、什么时候用，附同一个词的实跑对比。

**简短回答：**就是抖音自己的三种搜索排序：relevance 是综合排序（App 默认），latest 是最新发布（从新到旧），most_liked 是最多点赞；只看最近的，再加 published_within（day、week 或 half_year）。三种排序返回的字段一样，每页 7 条左右，在 okdata 的抖音视频搜索上每页都是 $0.022。12 月 11 日实跑「露营装备」：默认排序的 7 条从 2024 年 5 月发的到 12 月 9 日发的都有；加上 most_liked 和 week，7 条全在 12 月 4 日到 9 日之间，按点赞从 15,274 排到 117。

在抖音里搜一个词，点开筛选，能看到三种排序：综合排序、最新发布、最多点赞。抖音网页接口里它们是数字：综合排序是 0，最多点赞是 1，最新发布是 2，开源爬虫里的 `sort_type` 说的就是这个。[抖音视频搜索](/zh/apis/douyin/videos/search/)的 `sort` 参数给它们起了好读的名字。不过 relevance、most liked 这些词听上去比实际更精确，下面说清楚每种到底拿到的是什么。

## 三种排序

| `sort` | App 里叫 | 排在前面的是 | 适合 |
|---|---|---|---|
| `relevance`（默认） | 综合排序 | 抖音对这个词的默认排序，和普通用户搜到的第一屏一致 | 看用户实际看到什么；内容研究 |
| `latest` | 最新发布 | 最新发布的匹配作品 | 每日监测，作品发出后尽快发现 |
| `most_liked` | 最多点赞 | 搜索结果里点赞最多的作品 | 找已经被验证过的形式和开头 |

综合排序怎么算，抖音没有公开过，而且排序会随时间变化，所以隔一周跑两次 `relevance`，结果很少对得上。`most_liked` 排的是这个关键词下搜索能给出的作品，不是这个话题的历史总榜。做监测要用 `latest`，但它只覆盖搜索愿意展示的作品，一条作品明明在线也可能搜不到。

## 不随排序变化的部分

- **字段。** 每条作品都有 `id`、`url`、`type`（`video` 或 `image`）、`text` 里的文案、`published_at`、点赞、评论、分享、收藏（`metrics.favorites`）、话题和作者。三种排序下 `metrics.views` 都是 null，因为抖音不公开播放量。
- **价格。** 一页就是一次调用，$0.022，跟排序无关。
- **翻页。** 每页 7 条左右（我们把「露营」翻到底的几次，每页 6 到 7 条）。把 `page.next_cursor` 原样作为 `cursor` 传回去，`page.has_more` 为 false 或者数据够用了就停；一个词最多能翻出多少条，见[抖音一个关键词能搜出多少条视频](/zh/answers/douyin-search-result-limit/)。

| 计划 | 调用次数 | 费用 |
|---|---|---|
| 一个关键词，三种排序各一页 | 3 | $0.066 |
| 一个关键词，`latest` 翻 5 页 | 5 | $0.11 |
| 10 个关键词，每天 `latest` 2 页，跑 30 天 | 600 | $13.20 |

## 示例：同一个词比较三种排序

```python
import os, requests

URL = "https://api.okdata.online/v1/douyin/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

seen = {}
for order in ["relevance", "latest", "most_liked"]:
    body = requests.get(URL, headers=H, timeout=60,
                        params={"query": "露营装备", "sort": order,
                                "fields": "id,published_at,metrics.likes"}).json()
    ids = [p["id"] for p in body["data"]["items"]]
    seen[order] = set(ids)
    print(order, len(ids), "条")
print("三种都出现的：", len(seen["relevance"] & seen["latest"] & seen["most_liked"]))
```

三种排序的重合通常不多，这正是用处所在：每种排序看到的是同一话题的不同切面。合并的时候按 `id` 去重。

## 实跑：默认排序和「一周内最多点赞」

2026 年 12 月 11 日，同一个词「露营装备」调了两次：

| 参数 | 条数 | 发布时间 | 点赞 |
|---|---|---|---|
| 只传 `query`（默认 `relevance`） | 7 | 2024-05-26 到 2026-12-09 | 161 到 411,687，不按点赞排 |
| `sort=most_liked` + `published_within=week` | 7 | 2026-12-04 到 2026-12-09 | 15,274 → 117，从高到低 |

默认排序排第一的是 4 月发的一条（41 万赞），第二条是两天前发的（3,032 赞）：综合排序会把老爆款和新视频混在一起。想看这周什么火，用 `most_liked` 加 `week`；做每日监测，用 `latest` 加 `day`。两次一共 $0.044。

## 限制

- 时间用 `published_within`（`day`、`week`、`half_year`）筛，时长用 `duration`（`under_1_min`、`1_to_5_min`、`over_5_min`）。有其他工具的用户反馈过抖音的时间筛选不严格，选了“一天内”还混进很早的视频；上面那次 7 条都在一周内，批量用时还是按 `published_at` 再筛一遍。要的时间段不在这三档里（比如上个月），就用 `latest` 往下翻，翻到 `published_at` 早于起点就停。
- 每个关键词能翻多深由抖音决定，页数会用完。关键词收窄一点（`露营装备 轻量化` 而不是 `露营`），能覆盖到的作品反而更多。
- 划线之前自己核对 `published_at` 和 `metrics.likes`，把排序当作抖音的排名，而不是保证。
- 接口整体介绍、字段和每千条的费用，见[抖音视频搜索 API](/zh/answers/douyin-video-search-api/)；每天盯品牌词，见[抖音关键词监测](/zh/answers/douyin-keyword-monitoring/)。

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

- [Douyin search filter: 综合排序, 最新发布 and 最多点赞, with sort_type 1 for most liked and 2 for latest (video_bug PR #37)](https://github.com/Sakeroux168/video_bug/pull/37) (读取于 2026-11-17)

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/Sakeroux168/video_bug/pull/37

更新于 2026-12-11
