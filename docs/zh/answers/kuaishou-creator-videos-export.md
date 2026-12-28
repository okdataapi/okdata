网页版：https://okdata.online/zh/answers/kuaishou-creator-videos-export/

# 快手博主的作品数据怎么批量导出？播放、点赞能一起拿吗？

> 输入快手用户 ID，按最新或最热分页拿到博主的全部作品：文案、播放、点赞、评论、分享和发布时间。实跑数据、每页价格和导出成表格的做法。

**简短回答：**把快手博主的用户 ID 交给 okdata 社媒数据 API 的快手账号作品接口，每页约 20 条作品，带文案、播放、点赞、评论、分享、收藏和发布时间，$0.022 一页，不用登录快手。导出 200 条作品就是翻 10 页，$0.22。账号本身的粉丝和总获赞用账号资料接口另查，$0.022 一次。

找快手达人合作前，品牌和 MCN 都想先看看这个人最近发了什么、每条大概多少播放，有没有偶尔一条爆、其他都很平的情况。快手 App 里只能一条条点开看，作品页上也不显示播放量，复制到表格里更是费劲。

## 先拿到用户 ID

接口要的是数字用户 ID，不是快手号。两种拿法：

1. 用[快手用户搜索](/zh/apis/kuaishou/users/search/)按名字搜，结果里的 `id` 就是。
2. 从这个博主任意一条视频的数据里读 `author.id`。

## 拉作品列表

调[快手账号作品](/zh/apis/kuaishou/users/videos/list/)，`id` 填用户 ID。`sort` 可选 `latest`（最新，默认）或 `popular`（最热）。每条作品有：

- `text`：文案和话题标签
- `published_at`：发布时间
- `metrics.views` / `likes` / `comments` / `shares` / `favorites`：播放、点赞、评论、分享、收藏
- `url`：作品链接

翻页把上一次返回的 `page.next_cursor` 传回去，游标 24 小时内有效。快手作品没有单独的标题，`title` 是空的，内容都在 `text` 里。

## 实跑一次

2026 年 11 月 29 日拉了「人民日报」快手号（用户 ID 1096637401）最新一页，返回 20 条作品，时间从 11 月 5 日到 11 月 27 日，花了 $0.02。20 条里播放最高的是 11 月 16 日那条，5,230,692 次；最低的是 11 月 27 日的一条，145,745 次，前后差了 30 多倍。点赞最高的一条 223,096，评论最多的 3,042。同一个号的作品之间差这么多很正常，所以看达人别只看平均数，把中位数和最低值也算出来。

## 导出成表格

| 要什么 | 接口 | 价格 |
|---|---|---|
| 作品列表 | [快手账号作品](/zh/apis/kuaishou/users/videos/list/) | $0.022 一页 |
| 粉丝、关注、总获赞 | [快手账号信息](/zh/apis/kuaishou/users/get/) | $0.022 |

脚本按 cursor 一页页翻，把每条作品的发布时间、文案、播放、点赞、评论写进 CSV，用 Excel 打开就能排序。一次比 10 个博主，各拉最近 3 页，是 $0.88。接进 Claude、扣子或 Dify 也行，直接问「这个快手号最近一个月哪条播放最高」。注册送试用额度。

## 用到的接口

- [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/) `kuaishou.users.videos.list`：$0.022/次 · 每页约 20 条视频
- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/) `kuaishou.users.get`：$0.022/次
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/) `kuaishou.users.search`：$0.022/次 · 每页约 20 个账号

## 更多快手内容

- [快手 API](https://okdata.online/zh/apis/kuaishou/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [人在海外，怎么拿快手达人和视频的数据？](https://okdata.online/zh/answers/kuaishou-data-outside-china-english/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [快手热榜怎么抓？有现成的接口吗？](https://okdata.online/zh/answers/kuaishou-hot-list-api/)
- [快手视频怎么按关键词搜索，再把评论导出来？](https://okdata.online/zh/answers/kuaishou-search-export-comments/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)
- [快手热榜：今日榜单](https://okdata.online/zh/tools/hot-search/kuaishou/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/kuaishou/users/videos/list/

更新于 2026-11-29
