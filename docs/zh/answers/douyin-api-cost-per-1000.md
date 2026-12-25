网页版：https://okdata.online/zh/answers/douyin-api-cost-per-1000/

# 抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算

> 通过 API 拿 1,000 条抖音评论、博主作品或关键词搜索视频分别要花多少钱：按 2026-12-18 实测的每页条数计算，并说明抖音开放平台和其他几类服务怎么计费。

**简短回答：**在 okdata 上，1,000 条抖音评论约 $0.125（每页 20 条、每页 $0.0025），1,000 条博主作品约 $0.125，1,000 条关键词搜索视频约 $3.146，因为搜索一页只有 7 条；抖音开放平台的视频搜索要单独申请权限，也没有拉取任意视频评论、任意博主作品的接口，文档里没有按次价格可比。这些条数来自 2026-12-18 的实测：搜索一页 7 条，评论一页 20 条，作品列表一页 20 条。

做一次抖音选题或竞品复盘，常见的量是：几个关键词各搜几页视频，挑出热门视频拉评论，再把几个对标博主的作品翻一遍。预算按“每 1,000 条多少钱”算最直观，但不同接口每页条数差得很多，抖音搜索一页只有几条，评论一页二十条，所以单价相同不代表每 1,000 条的成本相同。下面的条数都来自 2026-12-18 的实测。

## 每 1,000 条多少钱

| 要做的事 | 官方接口 | okdata 每次调用 | 每次返回条数（实测，2026-12-18） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 关键词搜索视频 | 视频搜索要单独开通“抖音视频垂搜（对外）”权限；测试应用每个 scope 每天最多 100 次；文档未列按次价格 | $0.022 | 7 | $3.146（143 次） |
| 某个博主的作品 | OpenAPI 列表里没有按账号翻页拉取任意博主作品的接口 | $0.0025 | 20 | $0.125（50 次） |
| 某条视频的评论 | 移动/网站应用的 OpenAPI 列表里没有拉取任意视频评论的接口；使用规范不允许搭建数据服务类应用 | $0.0025 | 20 | $0.125（50 次） |

每 1,000 条 = 每次价格 ÷ 每页条数 × 1,000，按整页取整计算次数。搜索按实测 7 条一页算，$0.022 ÷ 7 × 1,000 约为 $3.14，按整页要 143 次，即 $3.146。

官方那一栏的依据：[抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)的权限要求、[测试应用的每日上限](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test)、[OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list)和[能力使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec)，均为 2026-12-18 读取。申请流程和额度细节见[抖音开放平台接口怎么申请？](/zh/answers/douyin-open-platform-api-access/)。

## 其他几类服务怎么计费

| 服务类型 | 怎么计费 | 每 1,000 条怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个固定价格，一次返回一页 | 每次价格 ÷ 每页实际条数 × 1,000 | 每页实际返回多少条（抖音搜索一页明显比评论一页少）；搜索、评论、作品列表是否不同价 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定的调用次数或点数 | 月费 ÷ 额度全部用完时能拿到的条数 | 额度用不完时实际单价会更高；一个点数对应几次调用、几条数据 |
| 按结果计费的爬虫平台 | 按返回的结果条数计费，常按每 1,000 条报价，有的另按运行时长收费 | 每 1,000 条报价，加上运行时长、代理等附加费用 | 每次运行有没有最低消费；重试和翻页怎么计；评论是否只抓得到前几页 |

比较时把三类都换算成“每 1,000 条”，并用同一个关键词、同一条视频去试一页，看每页实际返回多少条，再算账。

## 我们怎么数的

2026-12-18 用测试 key 各调一次接口，按返回的 `items` 计数，扣费读自响应里的 `meta.billing.amount`：

- 视频搜索，query=露营装备：返回 7 条，扣 $0.022。
- 视频评论：取这次搜索结果里评论最多的一条视频（19,492 条评论）的第一页，返回 20 条，扣 $0.0025。
- 账号作品列表：同一位作者的第一页，返回 20 条，扣 $0.0025。

单价随目录调整时，表里的价格会跟着更新；实测条数是当天的结果，平台改版后可能变化。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=7630380483565686066
```

`id` 是视频的 aweme_id。下一页把响应里的 `next_cursor` 作为 `cursor` 传回去。接口说明见[视频评论](/zh/apis/douyin/videos/comments/list/)、[视频搜索](/zh/apis/douyin/videos/search/)和[账号作品列表](/zh/apis/douyin/users/videos/list/)。新 key 自带 $0.20 试用额度，够把上面三个接口各试几页。

## 相关

- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](/zh/answers/douyin-open-platform-api-access/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](/zh/answers/social-media-posts-cost-per-1000/)
- [抖音数据 API 对比](/zh/compare/douyin-data-apis/)

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [抖音爬虫的签名又失效了，是继续修还是换数据接口？](https://okdata.online/zh/answers/douyin-scraper-broke-signature/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [抖音开放平台：OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (读取于 2026-12-18)
- [抖音开放平台：抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-12-18)
- [抖音开放平台：测试应用及权限常见问题](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) (读取于 2026-12-18)
- [抖音开放平台：移动/网站应用能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list

更新于 2026-12-18
