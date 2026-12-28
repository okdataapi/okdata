网页版：https://okdata.online/zh/answers/tiktok-api-cost-per-1000/

# 通过 API 拿 1000 条 TikTok 视频或评论要多少钱？

> TikTok 视频和评论每 1000 条多少钱：官方接口能不能用，okdata 每次调用的价格和实测每页条数，以及按次、按月、按结果计费的服务各自怎么算。

**简短回答：**在 okdata 上，按关键词拿 1000 条 TikTok 视频花 $0.085，拿 1000 条评论花 $0.05：一次调用返回一页，视频搜索每页 30 条、$0.0025，评论每页 50 条、$0.0025。TikTok 官方不卖这类数据：Research API 只给通过审核的非商业研究者，每天 1000 次请求；Display API 只能读登录授权你应用的用户自己的视频。

跨境卖家选品时常这样做：在 TikTok 上搜一个品类词，看最新的 1000 条视频里哪些在带货，再翻播放最高的 20 条视频的评论区，看买家在问什么、抱怨什么。每周做一次，在 okdata 上的成本是 $0.135：34 页搜索结果，加 20 页评论（每页 50 条）。下面按数据类型拆开算，并列出 TikTok 官方接口能给什么。

## 1000 条 TikTok 视频和评论要多少钱

| 任务 | TikTok 官方接口 | okdata 每次调用 | 每次返回条数（2026-12-18 实测） | okdata 每 1000 条 |
|---|---|---|---|---|
| 按关键词搜视频 | 只有 Research API：限通过审核的非商业研究者，每天 1000 次请求 | $0.0025 | 30 | $0.085 |
| 话题标签下的视频 | 只有 Research API | $0.0035 | 20 | $0.175 |
| 某个账号的视频 | Display API：只限登录授权你应用的用户 | $0.0025 | 10 | $0.25 |
| 视频下的评论 | 只有 Research API | $0.0025 | 50 | $0.05 |

“每 1000 条”是单次价格乘以凑满 1000 条需要的调用次数（不足一页按一页算）。[Research API](/zh/answers/tiktok-research-api-access/) 对获批研究者没有列价格，视频和评论每次最多返回 100 条，但 TikTok 的 FAQ 写明创作者、广告主和商业用户不能申请，资格名单里也没有中国的机构。所以对品牌、代理商和卖家来说，官方这一列等于“不对商业用途开放”。

## 其他几类服务怎么计费

| 服务类型 | 怎么收费 | 1000 条怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次返回一页 | 单次价格 ÷ 每页实际条数 × 1000 | 各接口每页实际返回多少条；搜索、评论、主页是不是同一个价 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定请求次数或积分 | 月费 ÷ 额度全部用完能拿到的条数 | 用不满额度，单条成本就更高；一次 TikTok 请求扣几个积分 |
| 按结果计费的爬虫平台 | 按条或按每 1000 条结果计价，有的另收运行时长费 | 每 1000 条结果的单价，加上另收的运行费用 | 每次运行有没有最低消费；回复、重复数据算不算结果 |

## 实测怎么做的

2026 年 12 月 18 日（北京时间），我们用测试 key 每个接口各调一次，数了返回的条数：

- [视频搜索](/zh/apis/tiktok/videos/search/)搜 “standing desk”：30 条，扣费 $0.0025；
- [话题标签视频](/zh/apis/tiktok/hashtags/videos/list/) #desksetup：20 条，扣费 $0.0035；
- [账号视频列表](/zh/apis/tiktok/users/videos/list/) @nasa：10 条，扣费 $0.0025；
- [视频评论](/zh/apis/tiktok/videos/comments/list/)，NASA 一条有 12,340 条评论的视频：50 条，扣费 $0.0025。

每次返回都显示还有下一页。有些页会比满页少，我们在其他平台的测试里就碰到过，所以预算最好按你自己的关键词第一页实际返回的条数来算。表里的价格取自实时价目表，上面的金额是测试调用当时实际扣的。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/tiktok/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=7716662698146073886"
```

返回里带着下一页的 cursor。新注册的账户一般自带 $0.20 试用额度，够你先用自己的关键词看看每页实际几条，再定预算。

## 相关

- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](/zh/answers/tiktok-research-api-access/)
- [怎么把一条 TikTok 视频的评论全部导出成 CSV 或 Excel？](/zh/answers/export-tiktok-comments-csv/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](/zh/answers/social-media-posts-cost-per-1000/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 Instagram 帖子、评论或主页资料要多少钱？](/zh/answers/instagram-api-cost-per-1000/)

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/) `tiktok.hashtags.videos.list`：$0.0035/次 · 每页约 20 条视频
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`：$0.0025/次 · 每页约 10 条视频
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [Node.js 智能体（Vercel AI SDK）怎么把 TikTok、YouTube 数据做成工具？](https://okdata.online/zh/answers/node-agent-tiktok-youtube-tools/)
- [有没有能让 Cursor 搜 TikTok、Instagram 和 Reddit 的 MCP？](https://okdata.online/zh/answers/cursor-mcp-tiktok-instagram-reddit/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)

## 资料来源

- [TikTok for Developers：Research Tools 常见问题（额度、申请资格）](https://developers.tiktok.com/doc/research-api-faq/) (读取于 2026-12-18)
- [TikTok for Developers：Research API（申请资格）](https://developers.tiktok.com/products/research-api/) (读取于 2026-12-18)
- [TikTok for Developers：Display API 概览（2026-11-26 更新）](https://developers.tiktok.com/doc/display-api-overview/) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developers.tiktok.com/doc/research-api-faq/

更新于 2026-12-18
