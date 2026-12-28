网页版：https://okdata.online/zh/answers/competitor-accounts-tracking-cost/

# 每天盯 50 个竞品账号的更新，要花多少钱？

> 每天跟踪抖音、小红书、X、公众号 50 个竞品账号：每天几次调用、一个月多少钱，以及为什么每个账号查一页就够。

**简短回答：**每天看一次每个账号的最新一页，一个账号就是一次调用。50 个竞品按 20 个抖音、15 个小红书、10 个 X、5 个公众号算，在 okdata 上一个月 $22.20。再给 20 个抖音号每周记一次粉丝数，多 $0.20。

增长团队想每天早上收到一句话：竞品 A 昨天发了三条视频，其中一条已经 4 万赞。做到这一点不需要深挖。账号的作品列表是从新到旧排的，大多数品牌号一天发的内容装不满一页，所以每天每个账号查一次就够了。

## 50 个账号一个月的账单

| 平台 | 接口 | 账号数 | 每月次数 | 月费用 |
|---|---|---|---|---|
| 抖音 | [抖音账号作品列表](/zh/apis/douyin/users/videos/list/) | 20 | 600 | $1.50 |
| 小红书 | [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/) | 15 | 450 | $15.75 |
| X | [X 账号帖子列表](/zh/apis/x/users/posts/list/) | 10 | 300 | $0.75 |
| 公众号 | [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/) | 5 | 150 | $4.20 |
| 抖音粉丝数，每周一次 | [抖音账号信息](/zh/apis/douyin/users/get/) | 20 | 80 | $0.20 |

每天重读第一页还有个附带好处：最近几条内容的点赞和评论数也一起更新了，哪条新内容在起量，不用多花一次调用就能看出来。公众号是例外：历史文章列表里一般不带阅读和点赞，要逐篇调[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)。5 个公众号每天只查头条，每月多 150 次调用，$6.75。改成每周查一次，作品列表的调用量大约降到七分之一。

## 一个账号，一次调用

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/list/user_notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=5f1234567890abcdef123456' \
  --data-urlencode 'fields=id,title,published_at,metrics.likes,metrics.comments'
```

把返回的 ID 和昨天存的文件比一比，多出来的就是新内容。快照里顺手存下 `meta.fetched_at`，报告里就能写清楚数据是几点读的。

## 需要留意的

- 一天发好几页的资讯类账号，忙的日子要多翻一页。只有第一页全是新内容时才翻第二页。
- 先把账号 ID 准备好。抖音、小红书用主页 ID 或链接；公众号用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)查到的原始 ID，查一次存下来，不用每天查。
- 只覆盖公开内容。只投给特定人群的广告、已删除的内容都不会出现。

## 其他做法

账号不超过十个，自己关注、每天刷一遍也行。会员制数据平台卖的是现成的榜单，想看全行业排行时更划算。想要的是自己这份名单、放进自己的表格或 AI 日报里，上面这些调用更直接；完整搭法见[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [把一个博主的全部历史作品拉下来要多少钱？](https://okdata.online/zh/answers/creator-post-history-backfill-cost/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报？](https://okdata.online/zh/answers/ai-competitor-daily-report/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/vladkens/twscrape/issues/268

更新于 2026-11-12
