网页版：https://okdata.online/zh/compare/douyin-data-apis/

# 抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）

> 抖音视频、评论、用户数据 API 怎么选：抖音开放平台、第三方数据服务、开源爬虫和会员制数据平台 4 类方案的数据范围、收费方式、登录要求和风险对比，附 okdata 的接口和价格。

okdata 用一个 API key 读抖音公开数据，不需要抖音账号：视频搜索每页 $0.022，视频评论每页约 20 条 $0.0025，另有视频详情、播放量、评论回复、账号信息和作品；请求到了平台的调用，返回为空或出错也照常计费。其他路有四类：抖音开放平台的官方接口只能读授权给你应用的账号，关键词视频搜索要单独开通且不返回评论；第三方数据服务按次计费，各家覆盖、单价和计费规则不同；开源爬虫免费，但登录、签名和代理要自己维护；会员制数据平台按月或按年卖网页看板，适合不写代码的运营。

更新于 2026-11-12 · 其他方案核对于 2026-11-12

想在代码里拿到抖音视频、评论和账号数据，第一个问题往往是“有没有官方接口”。有，但它管的是授权给你的账号；要读竞品、博主和关键词下的公开内容，大多数团队最后用的是第三方数据服务、开源爬虫或会员制数据平台。下面先说 okdata 能拿到什么、多少钱，再按 4 类方案比。

## okdata 能拿到什么，多少钱

okdata 是按次计费的数据 API：148 个平台、1413 个接口，用同一个 key 调用，不需要抖音账号。抖音这一块：

- [视频搜索](https://okdata.online/zh/apis/douyin/videos/search/)：按关键词搜公开视频，每页 $0.022。
- [视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/)：每页约 20 条，$0.0025，每条带点赞数、回复数、时间和 IP 属地；1,000 条约 $0.125。
- [评论回复](https://okdata.online/zh/apis/douyin/comments/replies/list/)：按一级评论 ID 取楼中楼回复，每页 $0.0025。
- [账号作品](https://okdata.online/zh/apis/douyin/users/videos/list/)每页 $0.0025，[账号信息](https://okdata.online/zh/apis/douyin/users/get/)每次 $0.0025。
- [视频详情](https://okdata.online/zh/apis/douyin/videos/get/)每次 $0.0025，[播放量](https://okdata.online/zh/apis/douyin/videos/metrics/)每次 $0.0025。

另有账号搜索、热搜、话题视频、巨量算数和星图达人数据，价格写在各自页面上。计费规则：请求到了平台的调用按标价扣，返回为空、查不到或出错也一样；参数错误这类还没请求平台就被拦下的不扣费，见[计费说明](https://okdata.online/zh/docs/billing/)。新注册的账户一般自带 $0.20 试用额度，充值最低 15 美元，可以刷卡、支付宝或微信支付。各平台返回同一种结构，同一个 key 也能通过 [MCP](https://okdata.online/zh/mcp/) 给 AI Agent 用。

## 先看对比表

官方开放平台的情况来自抖音开放平台文档，读取于 2026-11-12；其他几类写的是这一类方案的共同特点，具体到某一家，以它自己的文档和价格页为准。

| 方案 | 能拿到的数据 | 怎么收费 | 登录 / Cookie | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| 抖音开放平台（官方） | 授权用户的资料、自己上传视频的基础信息、粉丝数据；开通“抖音视频搜索”能力后，可按关键词搜公开视频，但只返回标题、封面、作者和点赞数 | 文档没写逐个接口的价格 | 应用要审核；大部分接口要用户 OAuth 授权，搜索用应用凭证 | 最合规；OpenAPI 总表里已经没有视频列表和评论列表接口；规范禁止把用户数据做成数据服务 | 给自己或客户的账号做工具 |
| 第三方数据服务 | 公开的视频、评论和回复、账号资料和作品、搜索结果，覆盖范围各家不同 | 按次或按条计费；单价、充值门槛、失败和空结果是否扣费各家不同，有的价格要注册后才能看 | 一个 API key；个别创作者类接口可能要你自己的 Cookie | 不用自己维护爬虫；要看服务商的稳定性和计费规则 | 在代码或 AI Agent 里读别人的公开数据 |
| okdata | 视频搜索和详情、播放量、一级评论和回复（带 IP 属地）、账号信息和作品、账号搜索、热搜、话题视频、巨量算数和星图达人数据 | 评论每页 $0.0025，视频搜索每页 $0.022；送 $0.20，最低充 15 美元，刷卡、支付宝、微信支付 | 一个 key，不需要抖音账号 | 请求到了平台的空结果和出错也计费；只读 | 在代码或 AI Agent 里读公开数据 |
| 开源爬虫 | 关键词搜索、指定视频、评论和回复、创作者主页，多数还支持别的平台 | 免费，自己出机器和代理 | 多数要扫码、手机号或 Cookie 登录；也有用访客身份的，但拿不到搜索结果 | 登录和签名失效要自己修；有的许可证禁止商用；用登录账号跑有被限制的风险 | 学习、研究、小规模一次性任务 |
| 会员制数据平台 | 榜单、达人、带货、视频数据，网页看板加导出 | 按月或按年买会员，套餐越高能看的数据越多 | 平台账号 | 主要在网页上看；要接进自己系统，接口一般要单独咨询 | 运营和市场人员，不写代码 |

## 官方：抖音开放平台能做什么，不能做什么

抖音开放平台（open.douyin.com）是给通过审核的应用用的，绝大多数接口要抖音用户登录并授权给你的应用，读的是这个用户自己的东西：资料、上传的视频、粉丝数据。比如“查询视频基础信息”写明只能查 access_token 对应用户上传的视频；“获取用户粉丝热评”只对 3000 粉丝以上的账号返回数据。

我们查到的接口里，能读到未授权账号公开内容的只有[抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)：用应用自己的 client_token 调用，但要先开通“抖音视频垂搜”能力，有调用额度，返回字段只有视频 ID、标题、封面、作者昵称、头像、点赞数和链接，没有评论。

两点要提前知道：

- 2026-11-12 我们看到的 OpenAPI 总表里，已经没有视频列表和评论列表接口；原来的评论管理文档页打开显示“页面不存在”。
- 《能力申请及使用规范》写明，不得把用户个人数据用于“搭建数据服务类型的应用、后台统计分析、提供获取用户行为数据（点赞、评论、分享等）的服务”。

所以官方接口适合给自己或客户的账号做发布、管理和报表，不适合做竞品监测和关键词调研，详见[抖音开放平台的官方 API 能拿到别人的视频和评论吗](https://okdata.online/zh/answers/douyin-open-platform-api/)。

## 第三方数据服务

这类服务把抖音公开数据做成 HTTP 接口，你只要一个 key，不用抖音账号，也不用自己维护爬虫。它们之间的差别主要在这几处，选之前逐条核对：

- **覆盖**：有没有你要的接口，比如评论回复、播放量、账号搜索、话题视频；只看“支持抖音”不够，要看接口目录。
- **计费单位**：按次、按页还是按条；一页多少条。按页计费时，每页条数直接决定 1,000 条的成本。
- **失败和空结果**：超时、平台出错、参数错扣不扣费；返回成功但结果为空算不算钱。
- **价格是否公开**：有的价格页写得清清楚楚，有的要注册或联系客服才知道。
- **登录要求**：多数接口只要 key；个别创作者后台类接口可能要你提供自己的 Cookie，这时账号风险又回到你身上。
- **充值和付款**：最低充值金额、能不能用支付宝或微信支付、余额会不会过期。

okdata 在这几项上的答案写在上面一节和[计费说明](https://okdata.online/zh/docs/billing/)里：按页或按次计费，价格全部公开在接口页上，请求到了平台的空结果和出错照常计费，不需要你的 Cookie。

## 开源爬虫

开源爬虫一般用 Playwright 之类的浏览器自动化保存登录态，抖音这一块常见的能力是关键词搜索、指定视频、评论和二级回复、创作者主页，很多项目还同时支持小红书、快手等平台。也有项目不用你的 Cookie，而是生成访客身份去取数据；代价是抖音对访客不给搜索结果和话题作品，这类只能按视频链接或账号取。

开源方案免费，但要自己出服务器和代理，签名或页面一变就要有人修。用登录账号跑，还要承担账号被限制的风险。许可证也要看：有的项目用非商业许可证，只允许学习和研究，禁止商用和大规模爬取；有的仓库没有许可证文件。另外，抖音开放平台的开发者协议把用爬虫程序、拟人程序读取和获得平台数据列为“非法获取”，商业项目用之前要想清楚。更细的成本对比见[自己爬还是按次调用数据接口](https://okdata.online/zh/compare/scraping-vs-data-api/)。

## 会员制数据平台

这类平台卖的是会员：网页上看榜单、达人、带货和视频数据，按套餐导出 Excel。价格按月或按年，套餐越高能看的数据和导出条数越多。它们的长处是现成的分析和榜单，不写代码的运营和市场人员用起来最省事；短处是数据主要留在看板里，要把数据接进自己的系统或 AI Agent，接口通常要单独咨询，或者干脆没有。

## 怎么选

- **给自己或客户的账号做工具**（发布、回复自家评论、看自己的数据）：用抖音开放平台。
- **读竞品、博主、关键词下的公开视频和评论，要接进代码或 AI Agent**：用第三方数据服务。先比三件事：单价和每页条数、失败和空结果扣不扣费、价格是不是公开。
- **学习爬虫、做一次性研究，能接受账号风险**：开源爬虫，先看许可证允不允许你的用途。
- **运营看榜单、找达人，不写代码**：会员制数据平台。

## okdata 不做什么

- 不能发视频、发评论、点赞或私信，只读公开数据。
- 没有账号后台才有的数据，比如完播率、收益、你自己视频的流量来源。
- 评论只有平台默认的最热排序，不能按时间排；被删除、折叠的评论拿不到。
- 没有直播间实时数据。

## 怎么试

新注册的账户一般自带 $0.20 试用额度，不用绑卡。先搜视频，再取评论：

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备'

curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7301234567890123456'
```

完整流程和 Python 代码见[批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)，评论采集的专门对比见[抖音评论采集用什么](https://okdata.online/zh/compare/douyin-comment-scraping/)。

## 常见问题

### 抖音有官方 API 吗？能拿别人视频的评论吗？

有官方开放平台，但它基于用户授权，读的是授权账号自己的数据。我们 2026-11-12 看到的 OpenAPI 总表里没有评论列表接口，唯一能读未授权内容的视频搜索也不返回评论。别人视频下的评论只能通过第三方数据服务或爬虫拿。

### 抖音数据接口一般多少钱？

在 okdata，评论每页 $0.0025（1,000 条约 $0.125），视频搜索每页 $0.022，账号信息每次 $0.0025。第三方数据服务之间价格差别很大，有的公开、有的注册后才能看；比价时按同一个任务（比如 1 万条评论）算总价，再加上失败和空结果的计费规则。官方开放平台的文档没写逐个接口的价格；会员制数据平台按月或按年收会员费。

### 不登录抖音账号能拿数据吗？

能。第三方数据服务只要服务商的 key；有的开源项目用访客身份，不过拿不到搜索结果。多数开源爬虫要登录。

### 能拿到抖音视频的播放量吗？

抖音的大多数公开接口不给播放量。okdata 有单独的[视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/)接口，按视频 ID 或链接返回当前的播放、点赞和分享数，每次 $0.0025。

### 用第三方 API 合规吗？

公开数据也受平台协议和《个人信息保护法》约束。只采需要的字段、不留评论者身份、不转卖原始数据，风险会低很多。一般性说明见[采集公开社媒数据合法吗](https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/)，具体项目请咨询律师。

## 提到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.search.videos`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.get.video`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.list.video_comments`：$0.0025/次 · 每页约 20 条评论
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.get.user`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.list.user_videos`：$0.0025/次 · 每页约 20 条视频
- [抖音视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/) `douyin.metrics.video`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音博主的全部作品数据怎么导出？](https://okdata.online/zh/answers/douyin-creator-all-videos/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [抖音开放平台 OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (读取于 2026-11-12)
- [抖音开放平台 OpenAPI: 抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-11-12)
- [抖音开放平台：能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-11-12)
- [抖音开放平台：移动应用/网站应用服务协议](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) (读取于 2026-11-12)
- [中华人民共和国个人信息保护法](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) (读取于 2026-11-12)
- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)

## 其他对比

- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [抖音评论采集用什么？官方接口、第三方 API、开源爬虫、采集工具 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-comment-scraping/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
