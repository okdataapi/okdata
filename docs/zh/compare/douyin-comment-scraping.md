网页版：https://okdata.online/zh/compare/douyin-comment-scraping/

# 抖音评论采集用什么？官方接口、第三方 API、开源爬虫、采集工具 4 类方案怎么选（2026）

> 采集抖音视频评论和二级回复，用官方接口、第三方评论 API、开源爬虫还是通用采集工具？4 类方案的字段、收费方式、登录要求和风险对比，附 okdata 评论接口的价格和用法。

okdata 的抖音评论接口不用登录抖音账号：一级评论每页约 20 条 $0.0025，1,000 条约 $0.125，每条带点赞、回复数、时间和 IP 属地；二级回复每页 $0.0025；请求到了平台的调用，返回为空或出错也照常计费。其他方案分四类：抖音开放平台没有读别人视频评论的接口；第三方评论 API 按次或按页计费，各家单价和计费规则不同；开源爬虫免费，但多数要登录账号、自己维护，有的许可证禁止商用；通用采集工具（无代码采集器、爬虫平台上的现成爬虫）不用写代码，按订阅或按条收费，页面一改规则就要重配。

更新于 2026-11-12 · 其他方案核对于 2026-11-12

做口碑分析、竞品复盘或者给大模型喂用户反馈，最常见的需求是把一批抖音视频下的评论拉成一张表。工具很多，真正决定选哪个的是这几点：要不要登录抖音账号，能不能拿到二级回复，每 1,000 条多少钱，以及能不能接进代码或 AI Agent。下面先说 okdata 的评论接口怎么用、多少钱，再按 4 类方案比。

## okdata 的评论接口：字段、价格和限制

用法是三步：先拿到视频 ID（[视频搜索](https://okdata.online/zh/apis/douyin/videos/search/)、账号作品列表或分享链接），再一页页取评论，需要回复时拿评论 ID 去取回复。

- [视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/)：每页约 20 条，$0.0025，按抖音默认的最热排序；每条带 `text`、`likes`、`replies`、`published_at`、`ip_location` 和评论者。采 1,000 条一级评论约 $0.125。
- [评论回复](https://okdata.online/zh/apis/douyin/comments/replies/list/)：按一级评论 ID 和视频 ID 取楼中楼回复，每页约 20 条 $0.0025。
- [视频详情](https://okdata.online/zh/apis/douyin/videos/get/)：每次 $0.0025，可以先看评论数，估算要翻多少页。

一次调用是一页、扣一次费，把 `page.next_cursor` 原样传回就是下一页，你没要的页不收费（见[翻页说明](https://okdata.online/zh/docs/pagination/)）。请求到了平台的调用，返回为空、查不到或出错也照常计费；参数错误这类还没请求平台就被拦下的不扣费（见[计费说明](https://okdata.online/zh/docs/billing/)）。用 `fields` 参数可以只留需要的字段，比如不要评论者信息。新注册的账户一般自带 $0.20 试用额度，最低充 15 美元，刷卡、支付宝、微信支付都行；同一个 key 也能通过 [MCP](https://okdata.online/zh/mcp/) 给 AI Agent 用。

## 先比较这几点

**一级评论和二级回复。** 视频上显示的评论数包含楼中楼回复，还有一部分评论被折叠或删除，所以采到的一级评论一定比显示的数少。要回复，得看工具支不支持按评论取回复。为什么数不上，见[抓到的抖音评论比显示的少很多](https://okdata.online/zh/answers/douyin-comments-incomplete/)。

**字段。** 常用的是评论内容、点赞数、回复数、发布时间、IP 属地和评论者。做按省份统计，要有 IP 属地，见[抖音评论者的 IP 属地](https://okdata.online/zh/answers/douyin-comment-ip-location/)。

**登录和账号。** 用自己的抖音账号或 Cookie 去采，账号可能被限制，登录过期要重新扫码。

**成本和维护。** 开源工具不收钱，但要服务器、代理和人去修；API 按次或按页收钱，维护是服务商的事。

## 先看对比表

抖音开放平台一行来自它自己的文档，读取于 2026-11-12；其他几类写的是这一类方案的共同特点，具体到某一家，以它自己的文档和价格页为准。

| 方案 | 能拿到的数据 | 怎么收费 | 登录 / Cookie | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| 抖音开放平台（官方） | OpenAPI 总表里没有评论列表接口；视频搜索不返回评论 | 不适用 | 应用审核加用户授权 | 使用规范禁止提供获取用户行为数据（点赞、评论、分享等）的服务 | 不适合采别人视频的评论 |
| 第三方评论 API | 一级评论，多数还有评论回复接口 | 按次或按页计费；单价、每页条数、失败和空结果是否扣费、价格是否公开各家不同 | 一个 API key | 不用自己维护；要看稳定性和计费规则 | 接进代码、表格或 AI Agent，持续采 |
| okdata | 一级评论和二级回复，带点赞、回复数、时间、IP 属地 | 评论每页 $0.0025，回复每页 $0.0025；送 $0.20，最低充 15 美元 | 一个 key，不需要抖音账号 | 只有最热排序；请求到了平台的空结果和出错也计费 | 接进代码、表格或 AI Agent |
| 开源爬虫 | 搜视频再采评论，多数支持二级回复，有的能生成词云 | 免费，自己出机器和代理 | 多数要扫码、手机号或 Cookie 登录；用访客身份的拿不到搜索结果，要先有视频链接 | 登录和签名失效要自己修；有的许可证禁止商用和大规模爬取，有的仓库没有许可证文件 | 学习、研究、小规模任务 |
| 通用采集工具 | 无代码采集器按你配的规则采网页上的评论；爬虫平台上有现成的抖音评论爬虫，部分支持回复 | 采集器按月或按年订阅，有的模板按条另收费；平台上的爬虫按条计费，有的每次运行另收费 | 采集器采抖音一般要先手动登录、设置 Cookie；平台爬虫有的写明不用账号 | 页面改版后规则要重配；平台爬虫由第三方开发者维护，质量和用户量差别大 | 不写代码、偶尔导一批 |

## 官方：抖音开放平台

抖音开放平台的接口大多基于用户授权，读的是授权账号自己的数据。我们 2026-11-12 看到的 OpenAPI 总表里没有评论列表接口，唯一能读未授权内容的视频搜索也只返回标题、封面、作者和点赞数，不返回评论。《能力申请及使用规范》还写明，不得提供获取用户行为数据（点赞、评论、分享等）的服务。所以官方这条路采不了别人视频下的评论，详见[抖音开放平台的官方 API 能拿到别人的视频和评论吗](https://okdata.online/zh/answers/douyin-open-platform-api/)。

## 第三方评论 API

评论 API 的用法基本一样：视频 ID 进，一页评论出，再按评论 ID 取回复。多数服务一级评论和回复是两个接口。它们之间的差别主要在：

- **计费单位和每页条数**：按次、按页还是按条，一页多少条。按页计费时，每页条数直接决定 1,000 条的成本。
- **失败和空结果**：超时、平台出错扣不扣费；返回成功但没有评论算不算钱。
- **价格是否公开**：有的价格页写清每个接口，有的要注册或联系客服才知道。
- **字段**：有没有 IP 属地、评论者信息能不能去掉、回复是不是单独的接口。

okdata 在这几项上的答案写在上面第一节：按页计费（请求到了平台的空结果和出错也算）、价格全部公开、带 IP 属地，`fields` 可以去掉评论者。

## 开源爬虫

开源爬虫是很多人的第一选择：配置关键词或视频 ID，它会采视频和评论。几个共同点要提前知道：

- **多数要登录。** 一般用 Playwright 之类的浏览器自动化保存登录态，或者要你复制登录后的 Cookie；有的项目明说不登录采不到。用自己的账号跑，账号可能被限制。
- **也有不用 Cookie 的。** 有的项目生成访客身份取评论和回复，但抖音不给访客搜索结果，所以要先有视频链接。
- **功能表要看清。** 有的项目评论采集默认关闭，要在配置里打开；有的项目功能表里抖音评论还标着“未来实现”。
- **许可证。** 有的项目用非商业学习许可证，禁止商业用途和大规模爬取；有的仓库没有许可证文件，用于商业项目前要想清楚。
- **维护。** 签名算法或页面一变，就要等作者更新或者自己修。

抖音开放平台的开发者协议把用爬虫程序、拟人程序读取和获得平台数据列为“非法获取”。更细的成本对比见[自己爬还是按次调用数据接口](https://okdata.online/zh/compare/scraping-vs-data-api/)。

## 通用采集工具

这一类不用写代码，分两种：

- **无代码采集器**：可视化地配置采集规则，按月或按年订阅，有的高级版本带 API；有的模板只能云采集，按条另收费。采抖音通常要先在采集器的浏览器里手动登录、再设置 Cookie，抖音页面改版后规则要重配。用之前先看它的社媒方案里有没有列抖音。
- **爬虫平台上的现成爬虫**：有人把抖音评论爬虫做成按条收费的云端任务，有的页面写明不需要账号和 Cookie。价格差别很大，有的每次运行另收一笔；它们由第三方开发者维护，用之前看一下最近的成功率和用户数。

它们适合偶尔导一批、不想写代码的情况；要持续采、接进系统，API 的成本和维护都更可预期。

## 合规提醒

抖音开放平台的规范禁止开发者提供获取用户点赞、评论、分享等行为数据的服务。评论里有评论者的昵称和 IP 属地，属于个人信息。《个人信息保护法》第二十七条允许在合理范围内处理个人自行公开的信息，个人明确拒绝的除外，对个人权益有重大影响的要取得同意。做汇总分析时只留评论内容和需要的统计字段，不留评论者身份，风险会低很多。一般性说明见[采集公开社媒数据合法吗](https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/)，具体项目请咨询律师。

## 怎么选

- **要接进代码、表格或 AI Agent，持续采**：第三方评论 API。比单价和每页条数，再看失败和空结果扣不扣费、价格是否公开。
- **要二级回复**：选有单独回复接口的 API（okdata 有），或者支持二级评论的开源爬虫。
- **学习爬虫或做一次性研究**：开源爬虫，先看许可证允不允许你的用途。
- **手里已有视频链接，不想登录**：用访客身份的开源项目，或者任意一家评论 API。
- **不写代码、偶尔导一次**：通用采集工具。

## okdata 不做什么

- 评论只有最热排序，不能按时间排。
- 拿不到被删除、折叠或仅自己可见的评论，所以总数会少于视频显示的评论数。
- 不能发评论、回复、点赞或删除评论。
- 只读公开数据，没有你自己账号后台的评论管理功能。

## 怎么试

新注册的账户一般自带 $0.20 试用额度，不用绑卡：

```bash
curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7301234567890123456' \
  --data-urlencode 'fields=text,likes,replies,published_at,ip_location'
```

返回里 `page.next_cursor` 原样传回就是下一页。从关键词搜视频、再批量导出评论的 Python 代码见[批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)，导出后做情感分析见[抖音评论导出做情感分析](https://okdata.online/zh/answers/douyin-export-comments-sentiment/)。抖音其他数据接口的对比见[抖音数据接口有哪些](https://okdata.online/zh/compare/douyin-data-apis/)。

## 常见问题

### 抖音评论能用官方 API 采吗？

不能采别人视频的评论。我们 2026-11-12 看到的抖音开放平台 OpenAPI 总表里没有评论列表接口，视频搜索也不返回评论；平台规范还禁止开发者提供获取评论等用户行为数据的服务。

### 采抖音评论一定要登录吗？

不一定。第三方评论 API 只要服务商的 key，okdata 也不需要你的抖音账号；有的开源项目用访客身份，有的爬虫平台上的爬虫也写明不用账号。多数开源爬虫和无代码采集器要登录。

### 1 万条抖音评论大概多少钱？

在 okdata，一级评论每页约 20 条，1 万条约 500 页，是 $1.25。第三方评论 API 之间按次、按页、按条的计价方式不同，比价时按同一个任务算总价。开源爬虫不收费，但要算服务器、代理和账号成本；通用采集工具要算订阅费和按条的附加费。

### 能采到二级评论（楼中楼回复）吗？

能。okdata 和多数第三方评论 API 都有单独的评论回复接口，按一级评论 ID 取；不少开源爬虫也支持二级评论。

### 为什么采到的评论比视频显示的少？

视频显示的评论数包含回复，还算上了被折叠、删除和仅自己可见的评论。一级评论加上回复，也常常凑不满显示的数字，这是平台本身的限制。

## 提到的接口

- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.list.video_comments`：$0.0025/次 · 每页约 20 条评论
- [抖音评论回复](https://okdata.online/zh/apis/douyin/comments/replies/list/) `douyin.list.comment_replies`：$0.0025/次 · 每页约 20 条评论
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.search.videos`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.get.video`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [怎么导出抖音视频评论做情感分析？](https://okdata.online/zh/answers/douyin-export-comments-sentiment/)
- [怎么监控抖音上的品牌提及，每天拿到新发布的视频？](https://okdata.online/zh/answers/douyin-keyword-monitoring/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [抖音开放平台 OpenAPI 列表](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list) (读取于 2026-11-12)
- [抖音开放平台：能力申请及使用规范](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/platform-capabilities/usage-spec) (读取于 2026-11-12)
- [抖音开放平台：移动应用/网站应用服务协议](https://developer.open-douyin.com/docs/resource/zh-CN/dop/operation-standard/service-protocol/mobile-web-app-protocal) (读取于 2026-11-12)
- [中华人民共和国个人信息保护法](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) (读取于 2026-11-12)
- [okdata 文档：计费](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)
- [okdata 文档：翻页](https://okdata.online/zh/docs/pagination/) (读取于 2026-11-12)

## 其他对比

- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-data-apis/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
