网页版：https://okdata.online/zh/answers/kuaishou-data-outside-china-english/

# 人在海外，怎么拿快手达人和视频的数据？

> 不用快手账号和国内手机号，海外服务器也能读快手达人资料、最新作品，以及每条视频的播放、点赞、评论、收藏、转发，JSON 直接进表格或交给 AI。

**简短回答：**用okdata读快手公开数据，不用快手账号、国内手机号和 Cookie，海外也能调。盯 4 个达人和他们最新 20 条作品，跑一次花 $0.176，每条视频都带播放、点赞、评论、收藏和转发。

海外品牌和代理商看中国市场，抖音、小红书常有人盯，快手容易漏掉。可快手在下沉市场很强，做饭、三农、直播带货的达人都在这儿。团队人在海外，卡在同几个地方：App 要国内手机号，网页版不登录看不到多少，界面也没有英文。

用接口读就绕开了：发达人 ID 或关键词，返回 JSON。达人的粉丝、作品数、总获赞，每条视频的播放、点赞、评论、收藏、转发都在里面，脚本、表格、AI 助手都能直接用。

## 能拿到什么

| 想看 | 接口 | 价格 |
|---|---|---|
| 达人的粉丝、作品数、总获赞 | [达人资料](/zh/apis/kuaishou/users/get/) | $0.022 |
| 达人最新作品和数据 | [达人作品](/zh/apis/kuaishou/users/videos/list/) | $0.022 |
| 某个关键词、品牌、商品相关的视频 | [视频搜索](/zh/apis/kuaishou/videos/search/) | $0.022 |
| 某个领域有哪些达人 | [达人搜索](/zh/apis/kuaishou/users/search/) | $0.022 |
| 视频下面观众说了什么 | [视频评论](/zh/apis/kuaishou/videos/comments/list/) | $0.0025 |

## 实跑一次是什么样

2026 年 12 月 1 日用开源的 [kuaishou-creator-monitor](https://github.com/okdataapi/kuaishou-creator-monitor) 跑了 4 个美食号，和 6 天前那次对比，8 次调用花了 $0.16。

| 视频 | 播放 | 点赞 | 收藏 |
|---|---|---|---|
| #杂粮玉米大饼，11 月 25 日 | 91,258 | 781 | 899 |
| 同一条，12 月 1 日 | 340,858 | 3,298 | 3,136 |
| 另一位达人聊房子装修的视频，12 月 1 日 | 280,173 | 2,993 | 598 |

这条菜谱视频 6 天播放涨到 3.7 倍，收藏是点赞的 95%。装修那条点赞差不多，收藏只有它的五分之一。80 条视频按「收藏 / 点赞」排，前面全是教做菜的，有一条收藏比点赞还多。

对品牌来说，播放和点赞说明大家看了什么，收藏说明大家打算回头照着用，从锅具到面粉，后者离下单更近。

## 海外团队的周表怎么做

1. 挑出你这个品类的达人，或者用达人搜索找。
2. 每周读一次他们的资料和最新作品，每条视频存一行。
3. 按「收藏 / 点赞」和「比上周涨了多少播放」排序。
4. 把排在前面的几行交给 AI 助手，翻译标题、写周报。

每周盯 10 个达人，一个月约 $1.76。同样的调用在 Claude、Cursor 或任何 MCP 客户端里也能用（[okdata MCP](/zh/mcp/)），可以直接问：「这几个快手做饭的达人，这周谁的收藏涨得最多？」

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/) `kuaishou.users.get`：$0.022/次
- [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/) `kuaishou.users.videos.list`：$0.022/次 · 每页约 20 条视频
- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/) `kuaishou.videos.search`：$0.022/次 · 每页约 10 条视频
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/) `kuaishou.users.search`：$0.022/次 · 每页约 20 个账号
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/) `kuaishou.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多快手内容

- [快手 API](https://okdata.online/zh/apis/kuaishou/)
- [快手 API Python 教程：搜索、作品数据、账号作品和评论（2026）](https://okdata.online/zh/guides/kuaishou-api-python/)
- [快手博主的作品数据怎么批量导出？播放、点赞能一起拿吗？](https://okdata.online/zh/answers/kuaishou-creator-videos-export/)
- [快手视频怎么按关键词搜索，再把评论导出来？](https://okdata.online/zh/answers/kuaishou-search-export-comments/)
- [快手作品 ID 是什么，v.kuaishou.com 短链怎么用？](https://okdata.online/zh/answers/kuaishou-video-id-short-link/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [快手热榜怎么抓？有现成的接口吗？](https://okdata.online/zh/answers/kuaishou-hot-list-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)
- [快手热榜：今日榜单](https://okdata.online/zh/tools/hot-search/kuaishou/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://github.com/okdataapi/kuaishou-creator-monitor

更新于 2026-12-01
