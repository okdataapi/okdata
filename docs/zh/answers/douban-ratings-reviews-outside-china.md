网页版：https://okdata.online/zh/answers/douban-ratings-reviews-outside-china/

# 海外片方要看豆瓣口碑，怎么批量拿评分和短评？

> 给海外发行方、流媒体做豆瓣口碑报告：评分、短评、长影评都能用接口拿，调用方在哪个国家都行。实跑一部 12 月热播剧，热门和最新两种排序看到的口碑差得很远。

**简短回答：**用接口读豆瓣，不用豆瓣账号：okdata 在任何国家都能返回条目的评分和评分人数、带星级和赞数的短评，以及长影评。短评一页 $0.035，约 20 条；热门、最新各翻 5 页，一共 $0.35。

做影视出海和版权生意的团队常接到这类需求：海外发行方想知道一部片在国内口碑怎么样，流媒体平台买剧之前想看看豆瓣上的观众怎么说，报告要英文，最好每周都能更新。豆瓣你自己天天刷，翻几页短评不难。难的是客户要的是能复跑的数字，最好让他们放在海外服务器上的智能体自己去取。

okdata 做的就是中间这一步。客户发请求，我们读取豆瓣公开数据，返回 JSON，调用方在哪个国家都行，也不需要豆瓣账号。字段名是英文，短评正文保留中文，翻译交给模型；评论者不带昵称。

## 能拿到什么

| 想看什么 | 接口 | 价格 |
|---|---|---|
| 评分、评分人数、类型、演员、首播日期 | [条目详情](/zh/apis/douban/titles/get/) | $0.035 |
| 短评：星级、赞数，按热门或最新排 | [短评](/zh/apis/douban/titles/comments/list/) | $0.035 |
| 长影评：按热门或最新排 | [影评列表](/zh/apis/douban/titles/reviews/list/) | $0.035 |
| 一篇长影评的全文 | [影评全文](/zh/apis/douban/reviews/get/) | $0.035 |
| 这周什么在热 | [热门剧集](/zh/apis/douban/tv/trending/)、[热门电影](/zh/apis/douban/movies/trending/) | $0.035 |

条目 ID 就是 `movie.douban.com/subject/` 后面那串数字，热门榜返回的每部片也都带着它。

## 实跑：同一部剧，两种排序

12 月 13 日上午，《两京十五日》在豆瓣热门剧集里排第 2：11 月 20 日首播，26 集，273,629 人打分，6.5 分。我们把短评按热门、最新各翻了 5 页，10 次调用，$0.35。

| 星级 | 热门 5 页（打星 82 条） | 最新 5 页（打星 98 条） |
|---|---|---|
| 5 星 力荐 | 9 | 17 |
| 4 星 推荐 | 46（56%） | 10（10%） |
| 3 星 还行 | 9 | 39 |
| 2 星 较差 | 7 | 20 |
| 1 星 很差 | 11 | 12 |

- **热门第 1 页最凶。** 18 条打了星的里 8 条是 1 星或 2 星，赞最多的那条差评就一句「这拍的，演员的问题倒变得次要了……」，8,333 个赞。
- **热门第 2 到 5 页大半是 4 星。** 64 条里 41 条。这些 4 星短评赞的中位数是 3,533，内容多在聊角色和剧情，很少提演员。
- **最新排序里最多的是「还行」。** 98 条里 3 星 39 条，赞的中位数只有 137。

长影评又是另一个样子。热门长影评第 1 页 20 篇，12 篇 1 星、7 篇 5 星，中间只有 1 篇 4 星，这一页 $0.035。

所以给客户写口碑报告，只取一种排序，结论会跟着那种排序偏。两种排序都抽，再看一页长影评，评分和评分人数当锚点。还有个坑：热门排序翻页时前后页会重复，我们拿到的 100 条里有 15 条出现了两次，统计前先按评论 ID 去重。

## 每周追一部剧的口碑

1. 每周记一次条目详情里的评分和评分人数。
2. 短评热门、最新各翻 3 页，再加 1 页热门长影评，按 ID 去重。
3. 交给 AI 助手翻成英文、归纳好评和差评，和上周对比。

一部剧每周 $0.28。只返回公开数据；每次结果都是当时的快照，`meta.fetched_at` 记着读取时间，写进报告里客户更放心。

这些调用在 Claude、Cursor 这类 MCP 客户端里也能直接用（[okdata MCP](/zh/mcp/)），问一句「这周豆瓣观众怎么评价《两京十五日》，主要在吐槽什么」就行。B 站的同类做法见[海外团队怎么拿到 B 站数据](/zh/answers/bilibili-data-outside-china-english/)。新注册的账户一般自带 $0.20 试用额度，可以先跑一遍。

## 用到的接口

- [豆瓣条目详情](https://okdata.online/zh/apis/douban/titles/get/) `douban.titles.get`：$0.035/次
- [豆瓣短评](https://okdata.online/zh/apis/douban/titles/comments/list/) `douban.titles.comments.list`：$0.035/次 · 每页约 20 条评价
- [豆瓣影评](https://okdata.online/zh/apis/douban/titles/reviews/list/) `douban.titles.reviews.list`：$0.035/次 · 每页约 20 条评价
- [豆瓣影评全文](https://okdata.online/zh/apis/douban/reviews/get/) `douban.reviews.get`：$0.035/次
- [豆瓣近期热门剧集](https://okdata.online/zh/apis/douban/tv/trending/) `douban.tv.trending`：$0.035/次 · 每页约 20 条结果
- [豆瓣近期热门电影](https://okdata.online/zh/apis/douban/movies/trending/) `douban.movies.trending`：$0.035/次 · 每页约 20 条结果

## 更多豆瓣电影内容

- [豆瓣电影 API](https://okdata.online/zh/apis/douban/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-13）：

- https://github.com/duncanlang/Letterboxd-Extras/issues/29
- https://github.com/Technosoft2000/docker-calibre-web/issues/100

更新于 2026-12-13
