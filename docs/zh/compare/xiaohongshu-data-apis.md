网页版：https://okdata.online/zh/compare/xiaohongshu-data-apis/

# 小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）

> 小红书笔记、评论、博主数据 API 怎么选：小红书开放平台和聚光、蒲公英，第三方数据服务，开源爬虫和 MCP，会员制数据平台，4 类方案的数据范围、计费、登录要求和风险对比。

要读别人的小红书笔记、评论和博主数据，可以用 okdata：笔记搜索每页约 20 篇 $0.045，评论每页约 10 条 $0.06，不需要小红书账号；请求到了平台的调用，返回为空、查不到或出错也照常计费。官方渠道读不到这些：小红书开放平台只做电商，聚光和蒲公英的 API 只给广告主看自己的投放和合作笔记。其余选择是第三方数据服务、要登录账号的开源爬虫和 MCP，以及按月买会员的数据平台；官方部分核对于 2026-11-12。

更新于 2026-11-12 · 其他方案核对于 2026-11-12

做小红书竞品监测、选题调研或博主筛选，要的数据基本是三样：按关键词搜到的笔记、笔记下的评论、博主的主页和作品。很多人先去找官方接口，发现小红书的开放平台管的是开店和投放；能读公开笔记的，是第三方数据服务、开源工具和数据平台。下面先说 okdata 能做什么，再按 4 类方案比：官方开放平台、第三方数据服务、开源爬虫和 MCP、会员制数据平台。

## okdata 能拿到什么、多少钱

okdata 是按次计费的数据 API，一个 key 就能用，不需要小红书账号：

- [笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/)：按关键词搜公开笔记，每页约 20 篇，$0.045。
- [笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/)：全文、全部图片和点赞、收藏、评论数，每次 $0.045；视频笔记用[视频笔记详情](https://okdata.online/zh/apis/xiaohongshu/videos/get/)拿视频地址和字幕，每次 $0.06。
- [笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/)：一级评论和回复，带 IP 属地，每页约 10 条 $0.06，1,000 条约 $6.00。
- [博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/)每次 $0.022，[博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/)每页 $0.035。
- 另有账号搜索、热点话题、蒲公英达人资料和报价、商城商品和评价等接口，价格写在各自页面上。

请求到了平台的调用，返回为空或出错也照常计费，笔记不存在时详情接口也一样；参数错误这类还没请求平台就被拦下的不扣费。新注册的账户一般自带 $0.20 试用额度，最低充 15 美元，可刷卡、支付宝、微信支付。同一个 key 也能通过 [MCP](https://okdata.online/zh/mcp/) 给 AI Agent 用。

## 先看对比表

官方开放平台的情况来自小红书自己的文档，读取于 2026-11-12。第三方和开源方案各家不同，表里写的是这一类的常见情况。

| 方案 | 能拿到的数据 | 怎么收费 | 登录 / Cookie | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| 小红书开放平台（官方） | 店铺的商品、订单、售后、库存、物流、财务；没有笔记搜索和评论接口 | 文档未写接口费用 | 企业资质，店铺授权；个人和个体店铺不行 | 合规；只管电商经营 | 小红书商家和电商服务商 |
| 聚光、蒲公英开放 API（官方） | 广告主自己的投放报表；广告素材笔记的评论（白名单）；蒲公英合作笔记的投后数据，只有评论数没有评论内容 | 未公开 | 要聚光推广资质；蒲公英应用要近 1 年累计消耗 500 万 | 只能看自己投的、合作过的笔记 | 品牌方和代理商看投放效果 |
| okdata | 笔记搜索和详情、视频地址和字幕、评论和回复（带 IP 属地）、博主信息和笔记列表、账号搜索、热点话题、蒲公英达人资料和报价、商城商品和评价 | 搜索每页 $0.045，评论每页 $0.06；送 $0.20 | 一个 key，不需要小红书账号 | 只读；请求到了平台的空结果和出错也计费；浏览量拿不到 | 在代码或 AI Agent 里读公开数据 |
| 其他第三方数据服务 | 笔记搜索、详情、评论、博主信息，常常还覆盖别的平台 | 按次或按页；有的公开价格，有的注册后才能看 | 服务商的 key | 失败、空结果、笔记不存在时扣不扣费，各家规则不同 | 要接进代码、量大的开发者 |
| 通用采集工具（无代码爬虫平台） | 搜索、笔记详情、评论，导出 JSON、CSV | 按结果条数或运行量计费 | 有的不用登录，有的要 Cookie | 爬虫多由第三方开发者维护，页面一改可能失效 | 偶尔导一批数据、不想写代码 |
| 开源爬虫 | 关键词搜索、笔记、二级评论、博主主页 | 免费，自己出机器和代理 | 扫码、手机验证码或 Cookie 登录 | 有的许可证只允许学习研究、禁止商用；登录和签名失效要自己修 | 学习、研究、小规模一次性任务 |
| 开源 MCP（自部署） | 搜索、笔记详情和评论、博主主页；有的还能发笔记和评论 | 免费 | 扫码登录自己的账号 | 操作都算在你的账号上 | 让 AI 替自己运营账号 |
| 会员制数据平台 | 笔记、博主、品牌投放数据，评论搜索，网页看板加导出 | 按月或按年买会员，导出条数按档位限制 | 平台账号 | 一般没有公开 API | 运营和市场人员，不写代码 |

## 官方：两个开放平台都不读公开笔记

**小红书开放平台**（open.xiaohongshu.com）是电商开放平台。API 目录只有公共、订单、售后、商品、库存、素材中心、物流、财务、即时零售、会员通、供货商这些类别；入驻要企业资质，商家自研要求店铺不能是个人或个体店铺。开发者协议还写明不得把用户数据用于应用之外的目的。

**小红书商业开放平台**集成了聚光、蒲公英、私信三方工具和千帆的 API，准入要先通过聚光推广资质，蒲公英应用要近 1 年在蒲公英累计消耗 500 万。和数据相关的接口都围绕你自己的投放：“获取广告素材评论”是白名单申请制，只能读自己广告素材笔记下的评论；蒲公英“获取投后数据”只能查报备过的合作笔记，时间跨度不超过 30 天，返回评论数但不返回评论内容。

结论很直接：别人的笔记、评论和博主数据，官方不提供。更多说明见[小红书有没有官方 API](https://okdata.online/zh/answers/xiaohongshu-official-api/)。

## 第三方数据服务

这类服务把公开数据做成 HTTP 接口，你用服务商的 key 调用，不用小红书账号。okdata 就属于这一类，接口和价格见上文。比较同类服务时，看三件事：

- **单价和计费单位**：按次、按页还是按条，一页有多少条。价格有的写在官网上，有的要注册、登录后台才能看到。
- **哪些情况扣费**：参数错、服务出错、超时扣不扣；搜索结果为空、笔记被删或 ID 不存在时扣不扣。不存在的笔记 ID 和空结果如果照价计费，量大时是一笔不小的钱，预算要算进去。
- **字段和覆盖**：评论有没有二级回复和 IP 属地，视频笔记能不能拿到视频地址和字幕。

无代码的通用采集工具也能导出小红书笔记和评论：在平台上选一个别人写好的爬虫，填关键词，跑完下载 JSON 或 CSV，按结果条数付费。适合偶尔导一批数据；要长期接进系统，爬虫失效时得等维护者修。

## 开源爬虫和 MCP

GitHub 上的小红书开源爬虫能做关键词搜索、读笔记和评论，有的支持二级评论和博主主页。它们大多要登录：扫码、手机验证码或者导入 Cookie。几个 star 多的项目在许可证或 README 里写明只能用于学习和研究、禁止商业用途，用之前要看清 LICENSE。

开源的小红书 MCP 是给 AI 用的：在本机起一个 MCP 服务，让 Claude、Cursor 搜笔记、读评论、看博主，有的还能发笔记和评论。它用你自己的账号扫码登录，有的要求同一账号不能同时在别的网页端登录。

用账号去跑的工具，风险都落在这个账号上。小红书用户服务协议禁止以“非法抓取、模拟下载”等方式盗取平台上的视频、图文和用户信息。封号风险的具体讨论见[采集小红书会不会封号](https://okdata.online/zh/answers/xiaohongshu-scraping-account-ban-risk/)，自己爬和按次调用的成本对比见[自己爬还是按次调用数据接口](https://okdata.online/zh/compare/scraping-vs-data-api/)，AI 客户端的 MCP 方案对比见[让 AI 读小红书、抖音、公众号的 MCP 有哪些](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)。

## 会员制数据平台

小红书方向的数据平台按月或按年卖会员，网页上看笔记、博主和品牌投放数据，有的带评论搜索；导出条数按会员档位限制。适合不写代码的运营和市场团队。要把数据接进自己的系统或 AI Agent，这类平台一般没有公开 API，得找数据接口。

## 怎么选

- **你是商家，要对接店铺订单和商品**：小红书开放平台。
- **你是品牌方，要看自己投放和合作笔记的效果**：聚光和蒲公英的开放 API，或者直接用它们的后台。
- **要读别人的笔记、评论和博主数据，接进代码或 AI Agent**：第三方数据服务，比如 okdata。比单价，也比计费规则：搜索结果为空、笔记被删时扣不扣钱。
- **想让 AI 用你的账号发笔记、回评论**：开源的小红书 MCP。
- **学习或一次性研究，能接受账号风险**：开源爬虫。
- **运营看榜、找博主，不写代码**：会员制数据平台。

## okdata 不做什么

- 不能发笔记、评论、点赞、收藏或私信。
- 拿不到浏览量：小红书不公开这个数字，接口返回 null，并在 `meta.unavailable` 里写明原因。
- 拿不到只有登录才看得到的内容，比如首页推荐流和私密笔记。
- 没有你在蒲公英后台的订单和合作笔记投后报表这类账户私有数据；达人资料和报价有单独的[蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/)接口，每次 $0.045。

## 怎么试

新注册的账户一般自带 $0.20 试用额度，不用绑卡：

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=咖啡机 推荐'
```

把返回的笔记 `id` 传给笔记评论接口，就能一页页拉评论。完整流程见[导出小红书笔记评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)，接入 AI 客户端见 [MCP 页面](https://okdata.online/zh/mcp/)。

## 常见问题

### 小红书有官方数据接口吗？

有两个开放平台，都不读公开笔记。小红书开放平台只做电商；商业开放平台的聚光、蒲公英 API 只能读广告主自己的投放和合作笔记，评论内容只开放给白名单里的广告素材。

### 小红书评论接口一般多少钱？

在 okdata，评论每页约 10 条 $0.06，1,000 条约 $6.00，请求到了平台的空结果和出错也照常计费。别的第三方数据服务按次、按页或按条计费，有的价格要注册后才能看；比价时把空结果和不存在的笔记怎么计费一起算进去。

### 不登录小红书能拿到笔记和评论吗？

能。第三方数据服务和一部分通用采集工具都不用你的小红书账号。开源爬虫和开源 MCP 一般要登录。

### 能拿到小红书笔记的浏览量吗？

公开渠道拿不到，小红书不公开笔记的浏览量。点赞、收藏、评论、分享数可以拿到。

### 采集小红书评论合法吗？

《个人信息保护法》允许在合理范围内处理个人自行公开的信息，但有前提和例外。只留评论内容、不留评论者身份，风险会低很多。详见[按《个人信息保护法》，采集小红书评论合法吗](https://okdata.online/zh/answers/xiaohongshu-comments-collection-legal-china/)，具体项目请咨询律师。

## 提到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.get.note`：$0.045/次
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.list.note_comments`：$0.06/次 · 每页约 10 条评论
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.get.user`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.list.user_notes`：$0.035/次 · 每页约 20 篇笔记
- [小红书视频笔记详情（视频地址）](https://okdata.online/zh/apis/xiaohongshu/videos/get/) `xiaohongshu.get.video`：$0.06/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [小红书用户 ID 和小红书号有什么区别，接口要哪个？](https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

- [小红书电商开放平台：API 文档](https://open.xiaohongshu.com/document/api) (读取于 2026-11-12)
- [小红书电商开放平台：开发者角色说明](https://open.xiaohongshu.com/document/developer/file/103) (读取于 2026-11-12)
- [小红书商业开放平台：接入说明（聚光、蒲公英）](https://ad-market.xiaohongshu.com/docs-center?bizType=943&articleId=4437) (读取于 2026-11-12)
- [小红书商业开放平台：获取广告素材评论](https://ad-market.xiaohongshu.com/docs-center?bizType=943&articleId=4692) (读取于 2026-11-12)
- [小红书商业开放平台：蒲公英获取投后数据](https://ad-market.xiaohongshu.com/docs-center?bizType=944&articleId=3199) (读取于 2026-11-12)
- [小红书用户服务协议](https://agree.xiaohongshu.com/h5/terms/ZXXY20220331001/-1) (读取于 2026-11-12)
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
- [抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-data-apis/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
