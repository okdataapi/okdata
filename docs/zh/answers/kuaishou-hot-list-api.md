网页版：https://okdata.online/zh/answers/kuaishou-hot-list-api/

# 快手热榜怎么抓？有现成的接口吗？

> 不登录快手，一次拿到快手热榜 50 个话题加置顶那条的排名、热度和搜索链接。11 月 29 日实跑数据、单价，以及怎么顺着热词找视频。

**简短回答：**有。okdata 社媒数据 API 的快手热榜接口一次返回快手热榜 50 个话题和置顶的那一条，共约 51 条，带排名、热度和快手搜索链接，$0.0025 一次，不用登录快手。每小时抓一次，一天是 $0.06。想看某个热词下的视频，再用快手视频搜索查。

快手热榜和抖音、微博的榜重合度不算高，三农、县城生活、地方赛事这类话题更容易冲上去。做下沉市场内容、找带货选题，或者给客户做快手舆情，都需要一份按时间存下来的快手热榜。快手 App 里能看榜，但没有开放接口，网页端还经常要求登录。

## 返回什么

调[快手热榜](/zh/apis/kuaishou/trends/list/)，不用传参数，一次返回整张榜：

- `rank`：排名，置顶那条也算在里面
- `name`：热词
- `heat`：热度
- `url`：快手搜索页链接，点进去就是这个词下的视频

数据是最多 10 分钟前的快照。可以先在[快手热榜实时页](/zh/tools/hot-search/kuaishou/)看看效果。

## 实跑一次

2026 年 11 月 29 日抓了一次，返回 51 条，花了 $0.002。第 1 名「初心如炬 奏响和美乡村幸福曲」热度 13,019,264，第 2 名「2027国考笔试今日开考」13,018,495，前 7 名的热度都挤在 1,300 万出头，第 8 名掉到 11,566,503，第 51 名是 9,097,681。榜上能看到快手的特色：「湘超半决赛长沙队vs永州队」「乡村超级碗流行乐专场晋级赛」「阿图什杯决赛」这些地方赛事和乡村活动都在前 15 名里，同一天的百度热搜上一条都没有。

## 顺着热词找视频

| 要什么 | 接口 | 价格 |
|---|---|---|
| 快手热榜 | [快手热榜](/zh/apis/kuaishou/trends/list/) | $0.0025 |
| 热词下的视频 | [快手视频搜索](/zh/apis/kuaishou/videos/search/) | $0.022 |

把 `name` 当关键词交给视频搜索，就能拿到这个话题下的视频、播放和点赞，看是谁在带这波热度。

## 定时存档

每小时调一次，把整张榜和抓取时间存下来，过几天就能看出哪些话题只在快手火、在榜上待了多久。要和抖音、微博、百度放在一起比，看[一个接口拿全网热榜](/zh/answers/china-hot-lists-one-api/)。注册送试用额度。

## 用到的接口

- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/) `kuaishou.trends.list`：$0.0025/次 · 每页约 51 条榜单
- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) `kuaishou.videos.search`：$0.022/次 · 每页约 10 条视频

## 更多快手内容

- [快手 API](https://okdata.online/zh/apis/kuaishou/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [人在海外，怎么拿快手达人和视频的数据？](https://okdata.online/zh/answers/kuaishou-data-outside-china-english/)
- [快手视频怎么按关键词搜索，再把评论导出来？](https://okdata.online/zh/answers/kuaishou-search-export-comments/)
- [快手作品 ID 是什么，v.kuaishou.com 短链怎么用？](https://okdata.online/zh/answers/kuaishou-video-id-short-link/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [快手热榜：今日榜单](https://okdata.online/zh/tools/hot-search/kuaishou/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/kuaishou/trends/list/

更新于 2026-11-29
