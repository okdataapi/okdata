网页版：https://okdata.online/zh/compare/tiktok-data-apis/

# TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）

> 拿 TikTok 公开数据的几条路：官方 Research API、Display API、商业内容 API，自己爬，第三方按次付费接口，按谁能用、数据多新、价格和条款限制对比，附一次实测。

okdata 用一个 key 读 TikTok 公开的视频、评论、账号和话题，不用申请：视频搜索每页约 30 条 $0.0025，折合每千条约 $0.085；评论每页约 50 条 $0.0025。TikTok 官方的 Research API 没写收费，但只给审核通过的非营利研究者，每天 1,000 次请求、最多 10 万条记录，申请地区只有美国、欧洲、加拿大和巴西；Display API 只能读登录授权过你应用的用户，商业内容 API 只有在欧盟投放的广告。自己爬违反 TikTok 服务条款：条款写明，没有 TikTok 书面许可，不得用任何自动化系统抓取平台上的数据。

更新于 2026-12-24 · 其他方案核对于 2026-12-24

国内团队要 TikTok 上的公开数据，用途大多是这几种：出海品牌看自己品类在 TikTok 上被怎么拍、评论区在说什么，跨境卖家选品，做达人营销的找海外达人。TikTok 官方有三个接口和公开数据沾边，可公司一个都用不上：Research API 只给审核通过的非营利研究者，申请地区也只有美国、欧洲、加拿大和巴西；Display API 只能读登录授权过你应用的用户；商业内容 API（Commercial Content API）只有广告。剩下两条路，一是自己爬，TikTok 条款明令禁止；二是第三方按次付费接口。下面先说 okdata 能拿到什么、多少钱，再看 12 月 24 日跑的一个小任务，最后放对比表。

## okdata 能拿到什么，多少钱

okdata 是按次计费的只读数据 API：146 个平台用同一个 key，不需要 TikTok 账号，也不用申请开发者应用。TikTok 这一块：

- [视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/)：按关键词搜，可以按相关度、最新或最多点赞排，也能只看最近一天、一周、一个月、三个月或半年。每页约 30 条 $0.0025，折合每千条约 $0.085。
- [视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/)：任意公开视频的评论，带点赞数和回复数，每页约 50 条 $0.0025，折合每千条约 $0.05。
- [账号资料](https://okdata.online/zh/apis/tiktok/users/get/)：按用户名查粉丝数、获赞数、作品数和简介，每个 $0.0025。[账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/)每页 10 条，按最新或最热排，每页 $0.0025。
- [话题详情](https://okdata.online/zh/apis/tiktok/hashtags/get/)：总播放量和视频数，每次 $0.0025；[话题下的视频](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/)每页约 20 条 $0.0035。
- [单条视频](https://okdata.online/zh/apis/tiktok/videos/get/)按 ID 或链接取，每次 $0.0025；视频[字幕文本](https://okdata.online/zh/apis/tiktok/videos/transcript/get/)来自视频自带字幕，每次 $0.0025。
- 广告：[TikTok 广告库](https://okdata.online/zh/apis/tiktok/ads/search/)（在欧洲投放过的广告）和按国家查的[创意中心热门广告](https://okdata.online/zh/apis/tiktok/creative_center/ads/search/)。

新注册的账户一般自带 $0.20 试用额度，同一个 key 也能通过 [MCP](https://okdata.online/zh/mcp/) 接进 Claude、Cursor 这类 AI 工具。只想先看看的话，[TikTok 搜索工具](https://okdata.online/zh/tools/tiktok-search/)和 [TikTok 搜索趋势榜](https://okdata.online/zh/tools/hot-search/tiktok/searches/)免费，不用 key。

## 一次实测：12 月 24 日

北京时间 12 月 24 日 11:44–11:49（按最新排的那一页是 12:38 跑的），我们用测试 key 模拟一个厨电品牌看“空气炸锅”这个品类，搜英文关键词 `air fryer`，顺手记下每一步走 TikTok 官方接口能不能做。

| 步骤 | 拿到了什么 | okdata | 走 TikTok 官方接口 |
|---|---|---|---|
| 搜 `air fryer`，翻 3 页 | 90 条结果，去重后 87 条视频，来自 79 个账号，66 条是英文；85 条是 2026 年发的，18 条是最近 7 天发的；合计 9,700 万次播放 | $0.0075 | 只有 Research API 能搜，只给审核通过的非营利研究者 |
| 同一个词按最新排，1 页 | 30 条，从新到旧排好，全是最近 11 天发的；最新一条发布 6 小时，10 条不到 48 小时 | $0.0025 | Research API 里，新视频最多要 48 小时才搜得到 |
| 同一个词只看最近一周 | 14 条，没有下一页 | $0.0025 | 只有 Research API |
| 播放最高的 10 个账号的资料 | 粉丝从 3,909 到 768,629。播放最高的那条视频（1,430 万次）恰好来自粉丝最少的这个 3,909 粉账号 | $0.025 | Research API；Display API 只能查登录授权过你应用的账号 |
| 评论最多的那条视频翻 2 页评论：讲空气炸锅里 PFAS（“永久化学物质”）的，8,457 条评论 | 99 条评论，去重后 92 条；19 条提到材质或垫纸，其中 12 条提到玻璃 | $0.005 | 只有 Research API |
| 一个 11.9 万粉的食谱账号，翻 2 页作品 | 20 条：最前面 3 条是 2025 年的（置顶视频排在最前），后面 17 条都是 2026 年 12 月 2–3 日发的，播放从 7,145 到 460 万 | $0.005 | Display API 要这个账号登录授权你的应用；或者 Research API |
| `#airfryer` 话题详情，加第一页话题视频 | 369 亿次播放，1,464,147 条视频；第一页 20 条，发布时间从 2022 年 1 月到 2026 年 12 月 | $0.006 | 只有 Research API |
| 合计 | 21 次调用 | $0.0535 | 品牌方用不了：TikTok 常见问题里问“创作者、广告主或商业用户能不能申请”，回答只有一个词：“No.” |

这次跑下来，有三点值得提前想好。第一，靠搜索才找得到真正的爆款：播放最高的那条空气炸锅视频，作者只有 3,909 个粉丝，按粉丝量拉达人名单的话根本轮不到它。第二，新鲜度差得不少：按最新排的那一页 30 条里有 10 条发布不到 48 小时，TikTok 自己说 Research API 里新视频最多要 48 小时才进搜索。第三，翻页会重复：90 条搜索结果里 3 条重复，99 条评论里 7 条重复，统计之前先按 ID 去重。

## 对比

官方那几行来自 TikTok 自己的产品页、常见问题、频率限制和服务条款，12 月 24 日读的是 Wayback Machine 在 11 月 25 日到 12 月 23 日之间存的版本，因为那天 TikTok 开发者网站从我们的网络打不开。其余几行写的是每一类做法的共同点，具体某家服务以它自己的文档和价格页为准。

| 做法 | 能拿到什么 | 花费 | 账号和门槛 | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| Research API（官方） | 公开视频、评论和账号，以及欧盟的 TikTok Shop；视频查询用的是存档数据 | 没写收费。每天 1,000 次请求、最多 10 万条记录，每次最多 100 条 | 符合地区要求的高校或非营利机构申请，要交研究方案、披露经费来源、通过伦理审查；大约 4 周内答复 | 访问令牌每 2 小时过期；配额整个机构共用，TikTok 说不批例外 | 美国、欧洲、加拿大、巴西的非营利研究 |
| Display API（官方） | 登录你的应用、授权了 `user.info.basic` 和 `video.list` 的用户的资料和视频 | 没写收费；默认每个接口每分钟 600 次 | 一个 TikTok 开发者应用，外加每个用户自己登录授权 | 没授权的人一个都读不了；不能搜索，没有评论 | 在自家产品里展示达人自己的视频 |
| 商业内容 API（官方） | 广告、广告主和定向信息，广告最后一次展示后保留一年；目前只有欧盟的广告 | 没写收费 | 提交申请，2 个工作日内答复 | 只有广告，没有普通视频 | 研究欧盟的广告投放 |
| 自己爬 | 网页端看得到的内容 | 代码不花钱；账号、代理和人力自己出 | 不需要，或者要登录账号 | 违反 TikTok 条款；页面一改就失效，还会被限流、封禁 | 偶尔查一次、学习研究 |
| 第三方按次付费接口 | 公开视频、搜索、评论、账号、话题；各家覆盖范围不同 | 按次、按页或按条计费；每页条数各家不同 | 一个 API key | 不用自己维护爬虫；取决于服务商和它的条款 | 品牌、代理商、卖家，以及要读别人账号数据的 AI 智能体 |
| okdata | 带时间筛选的视频搜索、评论、账号资料、账号作品和话题视频、单条视频、字幕文本、广告库和创意中心广告 | 搜索每页 $0.0025（每千条视频约 $0.085），评论每千条约 $0.05，账号资料每个 $0.0025；新注册的账户一般自带 $0.20 试用额度 | 一个 key；不用 TikTok 账号，也不用申请 | 只读；读不了私密账号和私信 | 在代码或 AI 智能体里用 TikTok 公开数据 |

## 每千条多少钱

TikTok 官方不卖这些数据，所以官方那一列写的是谁能拿到；okdata 的每千条价格 = 单次价格 ÷ 12 月 24 日实测里一次调用拿到的条数：

| 任务 | TikTok 官方接口 | okdata 每次 | 每次条数（实测） | okdata 每千条 |
|---|---|---|---|---|
| 关键词搜视频 | 只有 Research API；没写收费，只给审核通过的研究者 | $0.0025 | 30 | $0.085 |
| 一条视频的评论 | 只有 Research API | $0.0025 | 49 和 50 | $0.05 |
| 一个账号的作品 | Display API（要对方授权）；Research API | $0.0025 | 10 | $0.25 |
| 话题下的视频 | 只有 Research API | $0.0035 | 20 | $0.175 |
| 账号资料 | Research API；Display API（要对方登录） | 每个 $0.0025 | 1 | $2.50 |

更多接口的同类算法见 [1,000 条 TikTok 视频或评论要多少钱](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)。其他类型的服务各有各的计费方式，每千条要多少钱得照它们的价格自己算：

| 服务类型 | 怎么收费 | 1,000 条视频的成本 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据接口 | 每次请求一个价，一次返回一页 | 单次价格 ÷ 每页条数 × 1,000 | 每页实际有多少条（开筛选和不开筛选都试试），翻页有多少重复 |
| 包月套餐（单价按用满额度算） | 每月固定费用，含一定次数、点数或条数 | 月费 ÷ 额度能拿到的视频数 × 1,000 | 用不满额度，每条的实际成本就更高；每个接口一个点数能换多少也要看清 |
| 按结果计费的采集平台 | 每千条结果一个价，有的另收运行时长 | 标价，再加上运行或代理费用 | 每次运行有没有最低消费，空结果和重复结果算不算钱 |

## TikTok 的 Research API

Research API 是 TikTok 给独立研究开的公开数据入口，门槛写得很清楚。申请人要么在美国、欧洲经济区、英国、加拿大或瑞士的高校，要么在欧盟的非营利或独立研究机构，要么是巴西研究网络未成年人安全的高校或非营利组织。TikTok 说非营利机构这一类目前还在美国、英国、瑞士、挪威、冰岛和列支敦士登小范围测试。除了地区和机构，还要独立于商业利益、披露经费来源、交研究方案、承诺数据安全、通过伦理审查。光有 TikTok 开发者账号不够，一般 4 周内答复。国内的公司和高校都不在可申请的地区里。

审核通过以后，[常见问题](https://developers.tiktok.com/doc/research-api-faq/)写的配额是每天 1,000 次请求、各接口合计最多 10 万条记录，视频和评论接口每次最多返回 100 条，每天 UTC 零点（北京时间早上 8 点）重置。主研究员最多加 9 个合作者，配额整个机构共用。视频查询搜的是存档数据，原话是：“New videos take up to 48 hours to be added to the search engine, and statistics such as view count and follower count can take up to 10 days to update.”也就是新视频最多 48 小时才进搜索，播放数、粉丝数最多要 10 天才更新。访问令牌每 2 小时过期。更细的规则见 [谁能申请 TikTok Research API](https://okdata.online/zh/answers/tiktok-research-api-access/)。

## Display API 和商业内容 API

[Display API](https://developers.tiktok.com/doc/display-api-overview/) 有三个接口：`/v2/user/info/`、`/v2/video/list/` 和 `/v2/video/query/`，用来在你自己的产品里展示达人的资料和视频。它只能读登录并授权了 `user.info.basic`、`video.list` 的用户，每个接口默认每分钟 600 次（一分钟滑动窗口）。不能搜索，也没有评论接口，详见[这一篇](https://okdata.online/zh/answers/tiktok-display-api-other-accounts/)。

[商业内容 API](https://developers.tiktok.com/products/commercial-content-api)开放的是 TikTok 的广告库：广告、广告和广告主信息、定向信息，广告最后一次展示后还能查一年。研究者和从业者在哪个国家都能申请，TikTok 说 2 个工作日内答复，但现阶段只有在欧盟国家投放的广告。普通视频和评论都不在里面。

## 自己爬

TikTok 美国服务条款（2026 年 7 月 15 日更新版）在用户不得做的事里写着：“scrape, crawl, export or otherwise extract any data or content in any form, for any purpose, from the Platform using any automated system or software, including automated “bots,” except as approved in writing by TikTok USDS Joint Venture”。意思是：没有 TikTok 美国合资公司的书面许可，不得以任何目的、用任何自动化系统或软件（包括机器人）抓取、导出或提取平台上的任何数据或内容。

实际做起来，爬虫得跟着网页端的内部请求走，TikTok 一改就要跟着改，量一大还会碰到限流、封禁和登录验证。偶尔查一次、本来就要手工翻的活，自己写个脚本还说得过去。更完整的取舍见 [自己爬还是用数据 API](https://okdata.online/zh/compare/scraping-vs-data-api/)，法律方面的背景见 [采集公开社媒数据合法吗](https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/)。

## 第三方按次付费接口

这类服务把 TikTok 公开数据做成 HTTP 接口，一个 key 就能调，不用向 TikTok 申请。各家差别主要在这几处，值得逐条核对：

- **每页实际条数**：这次实测里，搜索每页 30 条，评论 49 和 50 条，账号作品 10 条，话题视频 20 条，但“最近一周”那次搜索只有 14 条。按页计费的话，页越满越划算。
- **重复**：90 条搜索结果里 3 条重复，99 条评论里 7 条重复。先按 ID 去重，再做统计。
- **新鲜度**：新视频多久能搜到，播放数是不是实时的。
- **覆盖范围**：评论和回复、账号作品、话题、字幕文本、TikTok Shop 商品和评价、广告。
- **条款**：拿到的数据能不能存、能不能公开发布，能在哪里用。

## 怎么选

- **你是符合条件的高校或非营利机构研究者**：申请 Research API。官方没写收费，按每天 10 万条算，一个月的配额能到 300 万条。
- **你要在自家产品里展示达人自己的 TikTok 视频**：用 Display API。
- **你研究的是欧盟的广告投放**：商业内容 API，或者这里的[广告库搜索](https://okdata.online/zh/apis/tiktok/ads/search/)。
- **你是品牌、代理商、跨境卖家或公司里的数据团队，要读别人账号的视频、评论和资料**：用按次付费接口。按实际每页条数算每千条成本，再看搜索结果有多新。
- **只是偶尔看一眼**：在 TikTok 里手动搜，或者用免费的 [TikTok 搜索工具](https://okdata.online/zh/tools/tiktok-search/)。

## okdata 做不到的

- 只读：不能发视频、发评论、点赞或发私信。
- 读不了私密账号、私信，也读不了你自己账号的后台数据。
- 视频搜索没有地区筛选，也不能指定精确日期范围：`published_within` 只有最近一天、一周、一个月、三个月和半年几档，更细的要拿到后按 `published_at` 自己筛。
- 没有推送和 Webhook；要盯新视频，就定时按最新排搜一次，记下已经见过的 ID。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=air fryer" \
  -d sort=latest

curl -G "https://api.okdata.online/v1/tiktok/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=7707744122332810528
```

要把评论导进表格，见 [把 TikTok 评论导出成 CSV](https://okdata.online/zh/answers/export-tiktok-comments-csv/)；按领域找达人，见 [按领域找 TikTok 达人](https://okdata.online/zh/answers/find-tiktok-creators-by-niche/)。

## 常见问题

### 公司能用 TikTok 官方接口读别人账号的视频吗？

普通视频不行。TikTok 的 Research Tools 常见问题对创作者、广告主和商业用户的回答是“No”；Display API 只能读登录授权过你应用的账号；商业内容 API 只有广告。这一块要靠第三方接口：在 okdata 上，搜索每页约 30 条 $0.0025。

### TikTok Research API 收费吗？国内能申请吗？

TikTok 的产品页和常见问题只写了申请条件和配额，没写收费。审核通过的项目每天 1,000 次请求、最多 10 万条记录，UTC 零点重置，TikTok 说配额不批例外。可申请的地区只有美国、欧洲（欧洲经济区、英国、瑞士）、加拿大和巴西，国内机构不在其中。

### Research API 的数据有多新？

TikTok 常见问题里说，视频查询用的是存档数据：新视频最多 48 小时才进搜索，播放数和粉丝数最多要 10 天才更新。这次实测里，在 okdata 上按最新排搜索，30 条从新到旧排好，最新一条是 6 小时前发的，10 条在 48 小时以内。

### 可以自己爬 TikTok 吗？

没有 TikTok 书面许可就不行。它的美国服务条款禁止用自动化系统或机器人以任何目的提取“any data or content in any form”。某个项目在你所在的地方合不合法，要问律师。

## 提到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.search.videos`：$0.0025/次 · 每页约 30 条视频
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.get.user`：$0.0025/次
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.list.video_comments`：$0.0025/次 · 每页约 50 条评论
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) `tiktok.list.user_videos`：$0.0025/次 · 每页约 10 条视频
- [TikTok 话题详情](https://okdata.online/zh/apis/tiktok/hashtags/get/) `tiktok.get.hashtag`：$0.0025/次
- [TikTok 话题作品](https://okdata.online/zh/apis/tiktok/hashtags/videos/list/) `tiktok.list.hashtag_videos`：$0.0035/次 · 每页约 20 条视频
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.get.video`：$0.0025/次
- [TikTok 视频字幕](https://okdata.online/zh/apis/tiktok/videos/transcript/get/) `tiktok.get.video_transcript`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [TikTok Display API 能读取别人账号的视频和评论吗？](https://okdata.online/zh/answers/tiktok-display-api-other-accounts/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [话题内容接口](https://okdata.online/zh/roles/topics-posts-list/)

## 资料来源

- [TikTok for Developers：Research API 申请条件（Wayback Machine 2026 年 12 月 14 日存档）](https://web.archive.org/web/20261214171607/https://developers.tiktok.com/products/research-api/) (读取于 2026-12-24)
- [TikTok for Developers：Research Tools 常见问题，2026 年 9 月 1 日更新（Wayback Machine 12 月 12 日存档）](https://web.archive.org/web/20261212112952/https://developers.tiktok.com/docs/en/research-api-faq) (读取于 2026-12-24)
- [TikTok for Developers：Display API 概览，2026 年 11 月 26 日更新（Wayback Machine 12 月 17 日存档）](https://web.archive.org/web/20261217191325/https://developers.tiktok.com/docs/en/display-api-overview) (读取于 2026-12-24)
- [TikTok for Developers：频率限制，2026 年 11 月 30 日更新（Wayback Machine 12 月 6 日存档）](https://web.archive.org/web/20261206081826/https://developers.tiktok.com/docs/en/tiktok-api-v2-rate-limit) (读取于 2026-12-24)
- [TikTok for Developers：Commercial Content API（Wayback Machine 2026 年 11 月 25 日存档）](https://web.archive.org/web/20261125090427/https://developers.tiktok.com/products/commercial-content-api) (读取于 2026-12-24)
- [TikTok 美国服务条款，2026 年 7 月 15 日更新（Wayback Machine 12 月 23 日存档）](https://web.archive.org/web/20261223205315/https://www.tiktok.com/legal/page/us/terms-of-service/en) (读取于 2026-12-24)

## 其他对比

- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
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
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
