网页版：https://okdata.online/zh/answers/douyin-open-platform-api/

# 抖音开放平台的官方 API 能拿到别人的视频和评论吗？

> 抖音开放平台覆盖什么（授权给你的账号、需单独申请权限的关键词搜索）、不覆盖什么（其他博主的视频和评论），以及不用审批拿到公开数据的办法。

**简短回答：**一般拿不到。抖音开放平台基于用户授权，应用只能看到登录并授权给它的账号的视频、评论和数据，不能查任意博主；关键词视频搜索要单独申请权限，获批后才能用。任意账号的公开视频、评论和主页数据，可以用 okdata 按次获取：搜索每页 $0.022，评论每页 $0.0025，账号信息每次 $0.0025。

抖音爬虫到了上限，比如评论只能抓到几百条，常见的建议是“改用官方 API，需要申请”。团队去申请、等审核，最后才发现官方 API 回答的是另一类问题：它是为代表授权用户做事的应用设计的。所以对别人的视频和评论来说，答案基本是拿不到。

## 官方平台是干什么的

抖音开放平台（open.douyin.com）让通过审核的应用，在用户登录并授予权限之后，操作这个用户的账号：他发布的视频和数据、他自己视频下的评论、粉丝数据、发布和分享、小程序等。企业号和巨量引擎的广告工具提供投放报表，巨量星图则是面向广告主的达人营销平台。

文档里确实有关键词视频搜索（权限 `aweme.dy.video_search`），但这是一项需要应用单独申请、获批后才能用的能力。从公开文档来看，它不提供的是：没有授权你应用的博主的作品列表、别人视频下的评论。而做调研、监测、竞品分析，要的恰恰是这些。

## 不需要授权的公开数据

okdata 覆盖的是任意公开账号的只读数据：

| 需求 | 接口 | 价格 |
|---|---|---|
| 搜索全部公开视频 | [视频搜索](/zh/apis/douyin/videos/search/) | 每页约 7 条，$0.022 |
| 任意博主的作品 | [账号作品列表](/zh/apis/douyin/users/videos/list/) | 每页 $0.0025 |
| 任意公开视频的评论 | [视频评论](/zh/apis/douyin/videos/comments/list/) | 每页约 20 条，$0.0025 |
| 任意账号的粉丝和获赞 | [账号信息](/zh/apis/douyin/users/get/) | $0.0025 |

一次竞品复盘：10 个账号，各取 3 页作品，再搜 5 个关键词、拉 50 页评论，共 $0.335。不用申请，不用 OAuth，$15 起充。

## 示例

```bash
curl -G "https://api.okdata.online/v1/douyin/list/user_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=MS4wLjABAAAA...' \
  --data-urlencode 'fields=id,text,published_at,metrics'
```

## 公开数据做不到的

- 完播率和粉丝画像。这些抖音只给账号本人和星图。播放量倒是能按条查，见[抖音视频播放量](/zh/apis/douyin/videos/metrics/)，一条 $0.0025；评论下的回复用[评论回复](/zh/apis/douyin/comments/replies/list/)取。
- 任何私密内容，以及任何操作（发布、回复、点赞）。

## 该用哪个

为自己的账号或客户的账号做产品时，用开放平台：回复自家视频的评论、发布内容、带完整私有数据的报表。这是合规的正路，数据也更全。自家账号以外的事情，比如竞品、还没签约的博主、关键词调研，用公开数据 API。很多团队两个都用。公开数据这一侧怎么做，见[竞品监测方案](/zh/solutions/competitor-monitoring/)。

怎么申请、测试应用每天能调多少次、能力使用规范怎么写，见 [抖音开放平台接口申请和额度](/zh/answers/douyin-open-platform-api-access/)；抖音视频和评论每 1,000 条多少钱，见 [抖音每 1,000 条多少钱](/zh/answers/douyin-api-cost-per-1000/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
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

- [抖音开放平台 OpenAPI: 抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-11-12)
- [抖音开放平台 OpenAPI: 获取用户公开信息](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/get-account-open-info) (读取于 2026-11-12)

更新于 2026-12-18
