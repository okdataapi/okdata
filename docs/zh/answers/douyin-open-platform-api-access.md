网页版：https://okdata.online/zh/answers/douyin-open-platform-api-access/

# 抖音开放平台接口怎么申请？调用额度多少，要收费吗？

> 抖音开放平台要先建应用、逐项申请能力：测试应用每个 scope 每天最多 100 次，120 天不上线会被封禁，上线要 ICP 备案。按官方文档逐条整理，附不用申请的按次方案。

**简短回答：**抖音开放平台的接口文档没有按次标价，但门槛不低：新建的应用是测试应用，每个 scope 每天最多调用 100 次，上线转正要求官网完成 ICP 备案，视频搜索还要单独开通“抖音视频垂搜（对外）”权限；不想走这套流程，okdata 按次收费，抖音视频搜索每页 $0.022，评论每页 $0.0025。测试应用的额度会随时间递减，创建 120 天后降到 0，满 120 天不上线会被自动封禁。平台的使用规范还明确，不得用拿到的数据搭建数据服务类应用或做后台统计分析。

常见的情况是这样的：团队要做选题或竞品监测，想按关键词拿抖音视频、再看看评论区，于是去抖音开放平台注册、建应用。建好才发现，这是一个“测试应用”，每项能力每天只能调几十到一百次；要转正得先给官网做 ICP 备案；视频搜索这项能力还得另外申请。下面把官方文档里和“申请、额度、费用”有关的规定逐条列出来，读取日期是 2026-12-18。

## 抖音开放平台官方接口的额度和费用（官方文档，2026-12-18 读取）

| 项目 | 官方规定 | 出处 |
|---|---|---|
| 应用状态 | 新创建的移动应用、网站应用默认是测试应用，开发调试完成后要上线才可商用 | [上线移动应用和网站应用](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) |
| 测试应用额度 | 按每个功能 scope 限制每日调用上限：创建后 30 天内 100 次/天，30–90 天 50 次/天，90–120 天 10 次/天，120 天后 0 次/天（均指未转正上线） | [测试应用及权限常见问题](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) |
| 测试应用封禁 | 测试应用满 120 天不上线会自动封禁，无法使用 | [FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq) |
| 上线转正 | 完善应用基础信息后，平台 2 个工作日内审核；官网需完成 ICP 备案，备案主体要与开发者主体一致，或为总分公司关系 | [上线移动应用和网站应用](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) |
| 能力申请 | 按平台要求提交资料，平台在 5 个工作日内反馈申请结果 | [能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) |
| 视频搜索 | Scope 为 `aweme.dy.video_search`，权限要求“抖音视频垂搜（对外）”，用 client_token 调用；keyword、count、device_id 必填，可按发布时间（不限、一天内、七天内、半年内）和排序（综合、最多点赞、最新发布）筛选 | [抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) |
| quota 怎么算 | 按 scope 消耗，每 24 小时清零（北京时间上午 8 点）；余量在“控制台-应用-能力管理”查看，当日用完可申请提额；用完时搜索接口返回 28003017“quota已用完” | [FAQ](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq)、[抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) |
| 费用 | 接口文档没有列出按次调用价格；服务协议第 5 条写明，平台会依据业务经营情况收取保证金，并可能收取技术服务费，收费方式和金额以平台另行通知为准 | [服务协议](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) |
| 用途限制 | 未经平台许可，不得以任何形式公开发布平台数据；不得把用户个人数据用于商业化用途，如搭建数据服务类型的应用、后台统计分析、提供获取用户行为数据（点赞、评论、分享等）的服务；单项能力超 60 天无任何调用量也属违规 | [能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) |

再看 [OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list)：个人资料、关系能力、内容能力大多要用户授权；内容能力里有“查询视频基础信息”，但这份列表里没有拉取任意视频评论的接口，也没有按账号翻页拉取任意博主作品的接口。

## 什么时候官方接口就够用

- 你做的是给抖音用户用的应用：用户登录授权，你代他发布、看他自己的数据。开放平台就是为这类应用设计的，额度和审核都围绕它。
- 你只需要少量关键词搜索做参考，申请到了“抖音视频垂搜（对外）”，而且用途符合使用规范。
- 你能接受测试期：测试应用的额度一个月后就开始递减，120 天内必须完成 ICP 备案和上线。

如果要的是别人的作品和评论，用来做竞品分析、舆情监测或交付给客户，官方接口就不合适了：列表里没有对应接口，使用规范也明确不允许搭建数据服务类应用或做后台统计分析。这类需求的区别，另见[抖音开放平台的官方 API 能拿到别人的视频和评论吗？](/zh/answers/douyin-open-platform-api/)。

## 同样的活在 okdata 上花多少

okdata 按次收费，不用建应用、不用备案、不用等审核，新 key 自带 $0.20 试用额度：

| 要做的事 | 接口 | 花费 |
|---|---|---|
| 一个关键词搜一页视频 | [视频搜索](/zh/apis/douyin/videos/search/) | $0.022，每页约 7 条 |
| 100 页关键词搜索（相当于测试应用首月一天的上限） | 视频搜索 ×100 | $2.20 |
| 20 个关键词每天各搜 1 页，跑 30 天 | 视频搜索 ×600 | $13.20 |
| 一条视频的 1,000 条评论 | [视频评论](/zh/apis/douyin/videos/comments/list/) ×50 | $0.125 |
| 一个博主最近 100 条作品 | [账号作品列表](/zh/apis/douyin/users/videos/list/) ×5 | $0.0125 |
| 一个账号的粉丝数和获赞 | [账号信息](/zh/apis/douyin/users/get/) | $0.0025 |

每 1,000 条视频和评论的完整算法、2026-12-18 的实测条数，见[抖音视频和评论每 1,000 条多少钱](/zh/answers/douyin-api-cost-per-1000/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营装备" \
  -d sort=most_liked
```

返回的是一页视频，含文案、作者、发布时间和点赞、评论、分享、收藏数。拿到视频 id 后，用[视频评论](/zh/apis/douyin/videos/comments/list/)翻页取评论。

## 相关

- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](/zh/answers/douyin-open-platform-api/)
- [抖音视频和评论每 1,000 条多少钱](/zh/answers/douyin-api-cost-per-1000/)
- [抖音数据 API 对比](/zh/compare/douyin-data-apis/)
- [官方 API 和数据 API 怎么选](/zh/compare/official-apis-vs-data-apis/)

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [怎么通过 MCP 让 Claude 读取抖音数据？](https://okdata.online/zh/answers/claude-douyin-data-mcp/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [抖音开放平台：OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (读取于 2026-12-18)
- [抖音开放平台：抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-12-18)
- [抖音开放平台：测试应用及权限常见问题](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/test) (读取于 2026-12-18)
- [抖音开放平台：上线移动应用和网站应用](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app) (读取于 2026-12-18)
- [抖音开放平台：FAQ（quota 和测试应用封禁）](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/common-question/faq) (读取于 2026-12-18)
- [抖音开放平台：移动/网站应用能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-12-18)
- [抖音开放平台：移动应用/网站应用服务协议](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list
- https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search

更新于 2026-12-18
