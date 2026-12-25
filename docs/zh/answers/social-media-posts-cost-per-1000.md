网页版：https://okdata.online/zh/answers/social-media-posts-cost-per-1000/

# 通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？

> 抖音、小红书、公众号、微博、B站和 X、TikTok、YouTube、Instagram、Reddit 各拿 1,000 条内容要多少钱：官方接口的价格或限制，对照按次计费的单价和实测每页条数。

**简短回答：**用 okdata 按关键词搜，1,000 条内容在抖音是 $3.146，小红书满页算 $2.25（2026-12-18 实测前两页只回来 9 条和 19 条，约合 $3.21），微博 $0.25，X $0.30，TikTok $0.085。一次调用就是一页结果，结果里已经带点赞、评论数和作者，多数任务不用再补调用。官方那边，抖音的搜索要单独申请且不许做数据服务，小红书和公众号没有读别人内容的接口，X 官方每 1,000 条 $5，YouTube 配额内免费但每天只能搜 100 次。

假设你在写一份新品上市复盘，想在每个平台各拿 1,000 条提到产品的内容。账单取决于两个数：每个平台一次调用多少钱，以及这一次实际返回多少条。2026-12-18 我们把每个接口各跑了一次，数了条数。

## 各平台 1,000 条的费用

| 平台和接口 | 官方接口 | okdata 每次调用 | 每次返回条数（实测） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 抖音：[视频搜索](/zh/apis/douyin/videos/search/) | 搜索要单独申请权限，且不允许做数据服务（[详情](/zh/answers/douyin-open-platform-api-access/)） | $0.022 | 7 | $3.146 |
| 小红书：[笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 没有笔记接口，开放平台只服务电商商家（[详情](/zh/answers/xiaohongshu-open-platform-api/)） | $0.045 | 9，第二页 19 | 约 $3.21（两次 28 条） |
| 公众号：[账号文章列表](/zh/apis/wechat_mp/accounts/articles/list/) | 只能拿自己账号已发表的文章（[详情](/zh/answers/wechat-mp-api-limits/)） | $0.022 | 10 | $2.20 |
| 微博：[帖子搜索](/zh/apis/weibo/posts/search/) | 关键词搜索只在面向签约企业的付费数据接口里（[详情](/zh/answers/weibo-official-api-2026/)） | $0.0025 | 10 | $0.25 |
| B站：[视频搜索](/zh/apis/bilibili/videos/search/) | 本页未核对 | $0.0025 | 20 | $0.125 |
| X：[帖子搜索](/zh/apis/x/posts/search/) | $5.00（每读一条 $0.005） | $0.006 | 20 | $0.30 |
| TikTok：[视频搜索](/zh/apis/tiktok/videos/search/) | 只有 Research API，仅限获批的非营利研究者，不对商业用途开放 | $0.0025 | 30 | $0.085 |
| YouTube：[视频搜索](/zh/apis/youtube/videos/search/) | 配额内免费：每个项目每天 100 次搜索 | $0.005 | 20 | $0.25 |
| Instagram：[话题帖子](/zh/apis/instagram/hashtags/posts/list/) | 免费，但要用自己的专业账号：7 天内最多 30 个话题，近期帖子只给 24 小时内的 | $0.005 | 10 | $0.50 |
| Reddit：[帖子搜索](/zh/apis/reddit/posts/search/) | 没有公开价格，商业用途要和 Reddit 另签协议 | $0.005 | 25 | $0.20 |

用的关键词：抖音、微博、B站是“露营装备”，小红书是“防晒霜 推荐”，公众号取的是一个大型新闻号的文章列表，X、TikTok、YouTube、Reddit 搜的是 standing desk，Instagram 是 #desksetup 话题。只有小红书出现了不满页：满页最多 20 条，所以 $2.25 是下限，我们这次第一页只有 9 条，实际单价就高于下限。公众号列表给的是标题、链接和发布时间，正文要另调[文章详情](/zh/apis/wechat_mp/articles/get/)，每篇 $0.022。

按满页算，抖音、小红书、微博、B站、X、TikTok、YouTube 各拿 1,000 条，合计 $6.406。

每个平台还有单独一页，评论价格和官方限制写得更细：[抖音](/zh/answers/douyin-api-cost-per-1000/)、[小红书](/zh/answers/xiaohongshu-note-search-api-price/)、[公众号](/zh/answers/wechat-official-account-api-price/)、[X](/zh/compare/x-twitter-data-apis/)、[TikTok](/zh/answers/tiktok-api-cost-per-1000/)、[YouTube](/zh/answers/youtube-api-cost-per-1000/)、[Instagram](/zh/answers/instagram-api-cost-per-1000/)、[Reddit](/zh/answers/reddit-api-pricing-2026/)。

## 其他几类服务怎么计费

| 服务类型 | 怎么计费 | 1,000 条怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次请求返回一页 | 单次价格 ÷ 每页条数 × 1,000 | 各平台一页实际回来多少条 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用、积分或条数 | 月费 ÷ 额度能换到的条数 × 1,000 | 用不满额度时，实际单价会更高 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 每次运行有没有最低消费；空结果、重复结果算不算钱 |

如果你还要发帖、要 X 2006 年以来的全量历史，或者只读自己的账号，官方接口更合适：Instagram 和公众号读自己账号的数据不收费。

## 拉一页，只留需要的字段

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' \
  --data-urlencode 'sort=latest'
```

下一页把 `page.next_cursor` 作为 `cursor` 传回去。每一页单独计费，金额在 `meta.billing.amount` 里。

## 估算容易偏的地方

- 平台对单个关键词能翻多深是有限的。不到 1,000 条就翻到底了，换一种排序或者把关键词拆细，比硬翻更有效。
- 有的平台全文和全部图片要另外付费：[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)每篇 $0.045。只给真正要细读的笔记调详情。
- 平台不展示的指标返回 null，并在 `meta.unavailable` 里注明原因。

如果这些内容是拿来做趋势判断的，可以看[趋势研究](/zh/solutions/trend-research/)里怎么归类。twscrape、MediaCrawler 这类开源工具没有调用费，但要准备账号、持续维护，适合偶尔拉一次、并且不嫌折腾的人。评论的价格见[评论这一页](/zh/answers/social-media-comments-cost-per-1000/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.022/次 · 每页约 10 篇文章
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频
- [Instagram 话题帖子](https://okdata.online/zh/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`：$0.005/次 · 每页约 10 条帖子
- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/) `reddit.posts.search`：$0.005/次 · 每页约 25 条帖子

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么按关键词搜 Reddit 帖子并收集评论](https://okdata.online/zh/guides/reddit-search-posts-and-comments/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)

## 资料来源

- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)
- [okdata 文档：分页](https://okdata.online/zh/docs/pagination/) (读取于 2026-11-12)
- [抖音开放平台：视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-12-18)
- [抖音开放平台：能力使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-12-18)
- [微信开放文档：获取成功发布列表](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) (读取于 2026-12-18)
- [X API：按量付费价格](https://docs.x.com/x-api/getting-started/pricing) (读取于 2026-12-18)
- [YouTube Data API：配额计算](https://developers.google.com/youtube/data/determine_quota_cost) (读取于 2026-12-18)
- [TikTok for Developers：Research API 常见问题](https://developers.tiktok.com/doc/research-api-faq/) (读取于 2026-12-18)
- [Meta for Developers：Instagram Platform 概览](https://developers.facebook.com/docs/instagram-platform/overview/) (读取于 2026-12-18)

更新于 2026-12-18
