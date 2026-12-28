网页版：https://okdata.online/zh/compare/x-twitter-data-apis/

# X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）

> 拿 X（推特）公开数据的几条路：X 官方按量付费 API、自己爬、第三方按次付费接口，按每千条价格、能搜多早、条款限制和维护成本对比，附一次实测。

okdata 用一个 key 读 X 公开数据，不需要 X 开发者应用：帖子搜索每页约 20 条 $0.006，折合每千条约 $0.30；账号资料每个 $0.0035，趋势每次 $0.012。X 官方 API 现在按量付费、没有订阅：每读 1,000 条帖子 5 美元，1,000 个账号 10 美元，趋势每次 1 美分；近期搜索只覆盖 7 天，全量历史搜索对按量付费账号开放，每月最多读 300 万条帖子；发帖、发私信、读自己账号的数据只能走官方。自己爬在代码上不花钱，但违反 X 的服务条款，条款写明 24 小时内读取超过 100 万条帖子的，每 100 万条按 1.5 万美元算违约金；第三方按次付费接口在每页条数、能搜多早和覆盖范围上各家不同。

更新于 2026-12-18 · 其他方案核对于 2026-12-17

国内团队要 X（推特）上的公开数据，常见三种用途：出海品牌看海外口碑和舆情，AI 产品要实时搜推特，研究团队攒语料。路也是三条：X 官方 API、自己爬、第三方按次付费接口。X 官方现在也按量付费了，所以几条路的区别已经不在“包月还是按次”，而在按什么计价（每条还是每页）、能搜多早、拿到的数据能怎么用、谁来维护。下面先说 okdata 能拿到什么、多少钱，再用 12 月 17 日跑的一个小任务把两边的价格各算一遍，最后放对比表。

## okdata 能拿到什么，多少钱

okdata 是按次计费的只读数据 API：148 个平台用同一个 key，不需要 X 账号，也不用申请开发者应用。X 这一块：

- [帖子搜索](https://okdata.online/zh/apis/x/posts/search/)：按最新或热门排，支持 X 的搜索语法，比如带引号的短语、`lang:`、`since:`、`until:`（[哪些语法能用](https://okdata.online/zh/answers/x-search-operators-api/)）。每页约 20 条 $0.006，折合每千条约 $0.30。
- [账号帖子](https://okdata.online/zh/apis/x/users/posts/list/)：某个账号发的帖子，从新到旧，每页 $0.0025。
- [账号资料](https://okdata.online/zh/apis/x/users/get/)：粉丝、关注、发帖数和简介，按用户名或 ID 查，一次最多 100 个 ID，每个账号 $0.0035。
- [单条帖子](https://okdata.online/zh/apis/x/posts/get/)：按 ID 或链接取，带浏览、点赞、转发和回复数，每次 $0.0025。
- [回复](https://okdata.online/zh/apis/x/posts/replies/list/)每页约 35 条 $0.0035，[引用帖](https://okdata.online/zh/apis/x/posts/quotes/list/)每条 $0.00033。
- [趋势](https://okdata.online/zh/apis/x/trends/list/)：全球或某个国家，每次 $0.012。只想看看的话，[X 趋势榜](https://okdata.online/zh/tools/hot-search/x/)免费，不用 key。

新注册的账户一般自带 $0.20 试用额度，同一个 key 也能通过 [MCP](https://okdata.online/zh/mcp/) 接进 Claude、Cursor 这类 AI 工具。

## 一次实测，两边各算一遍价

12 月 17 日北京时间 11:42–11:45，我们用测试 key 在 okdata 上跑了一个小任务，再按 X 官方价格页当天的标价（每千条帖子 5 美元、每千个账号 10 美元、趋势每次 1 美分）算同样的读取要多少钱：

| 步骤 | 拿到了什么 | okdata | 按 X 官方标价 |
|---|---|---|---|
| 搜 `"claude code"` 的最新帖子，翻 5 页 | 100 条帖子、82 个账号，全是前 12.4 分钟内发的；日文 49 条、英文 25 条、中文 24 条 | $0.03 | 100 条帖子读取，0.50 美元 |
| 同一个短语加 `since:2025-06-01 until:2025-06-02`，按热门排 | 20 条 2025 年 6 月 1–3 日的帖子 | $0.006 | 20 条帖子读取，0.10 美元，要走全量历史搜索 |
| 第一页 18 个账号的资料，一次查完 | 18 个账号，粉丝从 59 到 21,665 | $0.063 | 18 个账号读取，0.18 美元 |
| 6 月那批里回复最多的一条，再翻一页回复 | 帖子本身（130,243 次浏览、1,021 赞、55 条回复）和其中 35 条回复 | $0.006 | 36 条帖子读取，0.18 美元 |
| 美国趋势 | 29 个话题 | $0.012 | 1 美分 |
| 合计 | | $0.117 | 0.97 美元 |

这张表有两点值得看。一是账单主要看量，单价反倒其次：一个产品名的最新 100 条只覆盖了 12.4 分钟，全天盯这个词，一天就是几千条，X 官方每千条 5 美元，这里每千条约 $0.30。二是趋势这一项 X 官方更便宜：这里每次 $0.012，官方 1 美分。另外，X 对同一条帖子在同一个 UTC 日内只收一次钱，这次实测用不上，反复读同一批帖子的任务能省一些。

## 对比表

X 官方 API 这一行来自 X 自己的价格、搜索、频率限制和开发者协议页面，读取于 2026-12-17；其他几行写的是这一类方案的共同特点，具体到某一家，以它自己的文档和价格页为准。

| 方案 | 能拿到的数据 | 怎么收费 | 账号和准备 | 风险和维护 | 适合谁 |
|---|---|---|---|---|---|
| X API 按量付费（官方） | 近期搜索（最近 7 天）和全量历史搜索（最早到 2006 年 3 月）、账号、趋势、帖子计数、点赞、列表、Spaces；还能发帖、发私信、读自己账号的数据 | 每千条帖子 5 美元、每千个账号 10 美元、趋势每次 1 美分，读自己的数据每千条 1 美元；每月最多读 300 万条帖子；新付费账号一次性最多送 70 美元额度 | X 账号、开发者后台、建应用、绑卡、预充值 | X 官方认可；转给别人的数据只能是帖子和账号 ID | 要发帖或管理账号的产品、全量历史研究、必须按 X 自己的协议来的项目 |
| 自己爬 | 登录状态下浏览器能看到的内容 | 代码不花钱；账号、代理和人力自己出 | 登录的 X 账号 | 违反 X 条款，一天超过 100 万条有违约金条款；账号会被锁，X 一改版就要修 | 偶尔查一下、学习 |
| 第三方按次付费接口 | 公开帖子、搜索、账号资料、回复、趋势，覆盖范围各家不同 | 按条、按页或按次；每页条数和能搜多早各家不同 | 一个 API key，不用申请 X 开发者应用 | 不用自己维护爬虫；要看服务商的稳定性和条款 | 在代码或 AI Agent 里读 X 公开数据 |
| okdata | 支持 X 搜索语法的帖子搜索（实测搜到了 2025 年 6 月）、账号帖子、一次最多 100 个的账号资料、带浏览数的单条帖子、回复、引用帖、分国家趋势 | 搜索每页 $0.006（每千条约 $0.30），账号资料每个 $0.0035，趋势每次 $0.012；新注册的账户一般自带 $0.20 试用额度 | 一个 key，不需要 X 账号 | 只读 | 海外舆情监测、研究、要读 X 公开数据的 AI Agent |

## 每 1,000 条多少钱，按任务拆开算

官方一列按 X 价格页的单价折算（2026-12-18 读取）；okdata 一列用接口单价除以 2026-12-18 实测时一次调用实际返回的条数：

| 要做的事 | X 官方 API | okdata 每次调用 | 每次返回条数（实测） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 按关键词搜帖子 | $5.00（按读取的帖子计费） | $0.006 | 20 | $0.30 |
| 拉某个账号的时间线 | $5.00（读自己账号的帖子算 Owned Reads，$1.00） | $0.0025 | 16（@OpenAI 第一页） | 约 $0.16 |
| 拉一条帖子的回复 | $5.00（回复也按帖子读取计费） | $0.0035 | 36（一条有 1,378 条回复的帖子） | 约 $0.07 |
| 查账号资料 | $10.00（按读取的用户计费） | 每个账号 $0.0035，一次最多 100 个 | 每个账号 1 条 | $3.50 |

搜索每页都是满的 20 条；时间线有时不满一页，比如 @OpenAI 的第一页只回来 16 条，所以时间线类的预算要按实际拿到的条数算。[TikTok](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)、[YouTube](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)、[Instagram](https://okdata.online/zh/answers/instagram-api-cost-per-1000/) 也各有一页同样口径的实测，[跨平台汇总表](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)把 X 和其他平台放在一起比。

其他几类服务各有各的计费方式，每 1,000 条的成本要按它们自己的价格页去算：

| 服务类型 | 怎么计费 | 1,000 条帖子怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次请求返回一页 | 单次价格 ÷ 每页条数 × 1,000 | 一页实际回来多少条；搜索、时间线、回复、账号资料是不是同价 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用、积分或条数 | 月费 ÷ 额度能换到的条数 × 1,000 | 用不满额度时实际单价会更高；一个积分在不同接口上能换多少 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 每次运行有没有最低消费；空结果、重复结果算不算钱 |

## X 官方 API

用 X 账号登录开发者后台，接受开发者协议，建一个应用，再买额度，每次请求从额度里扣。没有合同、订阅，也没有最低消费；可以给每个账单周期设花费上限，也可以开自动充值。新付费账号最多能领 70 美元一次性赠送额度：保存第一张卡并第一次买额度后送 20 美元，第一次自动充值再按金额送一笔，最多 50 美元；送的额度 3 个月后过期。对国内团队来说，麻烦多半在前面几步：要有 X 账号，要在后台绑卡充值。

读取按返回的条数收费：每千条帖子 5 美元，每千个账号 10 美元，粉丝或关注列表每千条 10 美元，点赞每千条 1 美元。读自己的数据（自己的帖子、被 @ 的帖子、书签、粉丝等）算 Owned Reads，每千条 1 美元。写操作按次收费：发一条帖子 1.5 美分，带链接的 20 美分。帖子读取每个账单月最多 300 万条，再多要谈 Enterprise。

搜索分两种。近期搜索只覆盖最近 7 天，每次最多返回 100 条，每个应用每 15 分钟最多 450 次请求。全量历史搜索能搜到 2006 年 3 月，每次最多 500 条、每秒 1 次请求，对按量付费和 Enterprise 客户开放。两种搜索返回的每一条都按帖子读取计费。

开发者协议还限制了数据怎么往外给：通过数据集或 API 提供给第三方时，只能给帖子、私信和账号的 ID；没有 X 书面许可，30 天内给任何一个机构的帖子 ID 不能超过 150 万个。唯一的例外是通过下载表格这类非自动的方式，每天可以给每个用户最多 5 万条帖子或账号的完整数据。

## 自己爬

X 的服务条款（2026 年 10 月 9 日生效的版本）写得很直接：未经事先书面同意，以任何形式、出于任何目的爬取或抓取都被明确禁止。同一份条款还规定，违反条款并在任意 24 小时内请求、浏览或访问超过 100 万条帖子的，每 100 万条赔 1.5 万美元违约金（面向欧洲用户的版本是 1.5 万欧元）。

真做起来，爬虫要靠一批登录的账号加代理，账号会被锁，X 改一次页面就得改一次代码。早年那些靠未登录访问的开源爬虫，在 X 关掉未登录访问后都失效了，见 [snscrape 报 blocked (404) 怎么办](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)。自己爬适合偶尔查一下、本来就要手动看的情况，更完整的利弊见[自己爬还是用数据 API](https://okdata.online/zh/compare/scraping-vs-data-api/)。

## 第三方按次付费接口

这类服务把 X 的公开数据做成 HTTP 接口，一个 key 就能调，不用申请 X 开发者应用。各家差在下面这些地方，值得逐条问清楚：

- **计价单位**：按条、按页还是按次，每页多少条。按页计价，只有每页都返回满的时候才划算。
- **能搜多早**：`since:`、`until:` 能不能搜到几年前，还是只能拿最新的。
- **覆盖范围**：回复、引用帖、批量查账号、分国家趋势、带浏览数的单条帖子，有没有。
- **连续请求**：短时间连发请求会怎样。我们这次实测里，有几次连发的搜索请求被回了“忙，稍后重试”，几秒后重试就成功了。
- **条款**：拿到的数据能存多久、能不能对外展示，按哪里的法律算。

## 怎么选

- **要发帖、回复、发私信，或读自己账号的数据**：用 X 官方 API，读自己的数据每千条 1 美元，很难更便宜。
- **要全量历史和按时间的帖子计数，或者项目必须按 X 自己的协议来**：用 X 官方 API。
- **在代码或 AI Agent 里大量读公开帖子、账号和回复**：用按次付费接口，先比每千条多少钱、能搜多早。
- **只看趋势**：X 官方每次更便宜；只是看看，[免费趋势榜](https://okdata.online/zh/tools/hot-search/x/)可能就够了。
- **偶尔看一眼**：直接在 X 上手动搜。

## okdata 做不到的

- 只读：不能发帖、回复、点赞、发私信。
- 拿不到受保护账号和私信，也没有你自己账号的后台数据。
- 没有实时推送或 webhook；要盯关键词，就定时用 `sort=latest` 搜，做法见[在 X 上监测品牌提及](https://okdata.online/zh/answers/monitor-brand-mentions-x/)。
- 没有按时间的帖子计数；这次实测的美国趋势只有话题名和排名，没有帖子量。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/x/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query="claude code" lang:zh' \
  -d sort=latest

curl -G "https://api.okdata.online/v1/x/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d country=US
```

按月算帖子、账号和趋势的预算，见 [2026 年 X API 怎么收费](https://okdata.online/zh/answers/x-api-pricing-2026/)。

## 常见问题

### X 官方 API 之外，有按次付费的接口吗？

X 官方现在自己就是按量付费：每千条帖子 5 美元、每千个账号 10 美元，没有订阅。第三方接口按条、按页或按次收费；在 okdata 上，搜索每页约 20 条 $0.006，折合每千条约 $0.30。要发帖、发私信、读自己的数据，还是得用官方。

### 能搜 7 天以前的推文吗？

X 官方的近期搜索只覆盖 7 天；全量历史搜索能搜到 2006 年 3 月，对按量付费账号开放，同样每千条 5 美元。在 okdata 上，查询里加 `since:`、`until:` 就能搜更早的：实测搜 2025 年 6 月 1 日，返回了那几天的 20 条帖子。

### X 官方 API 每月最多能读多少条？

按量付费账号每个账单月最多读 300 万条帖子，再多要找 X 谈 Enterprise。

### 爬 X 的数据允许吗？

没有 X 的书面同意就不允许。X 条款禁止未经事先书面同意以任何形式爬取或抓取，并对 24 小时内超过 100 万条的情况规定了每百万条 1.5 万美元的违约金。具体项目在你所在的地方是否合法，要问律师；背景知识见[采集公开社交数据合法吗](https://okdata.online/zh/answers/is-scraping-public-social-media-data-legal/)。

## 提到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.search.posts`：$0.006/次 · 每页约 20 条帖子
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.get.user`：$0.0035/条 · 每次最多 $0.35
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.list.user_posts`：$0.0025/次 · 每页约 20 条帖子
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.get.post`：$0.0025/次
- [X 帖子回复](https://okdata.online/zh/apis/x/posts/replies/list/) `x.list.post_replies`：$0.0035/次 · 每页约 35 条帖子
- [X 趋势](https://okdata.online/zh/apis/x/trends/list/) `x.list.trends`：$0.012/次 · 每页约 30 条榜单

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [不开通 X 官方 API，怎么让 AI 智能体实时搜推特？](https://okdata.online/zh/answers/ai-agent-live-x-search/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)

## 资料来源

- [X API：按量付费价格和额度](https://docs.x.com/x-api/getting-started/pricing) (读取于 2026-12-18)
- [X API：按量付费账号的赠送额度](https://docs.x.com/x-api/getting-started/free-credits) (读取于 2026-12-17)
- [X API：帖子搜索介绍](https://docs.x.com/x-api/posts/search/introduction) (读取于 2026-12-17)
- [X API：频率限制](https://docs.x.com/x-api/fundamentals/rate-limits) (读取于 2026-12-17)
- [X API：开通接入](https://docs.x.com/x-api/getting-started/getting-access) (读取于 2026-12-17)
- [X 开发者协议和政策](https://docs.x.com/developer-terms/agreement-and-policy) (读取于 2026-12-17)
- [X 服务条款（2026 年 10 月 9 日生效）](https://x.com/en/tos) (读取于 2026-12-17)

## 其他对比

- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [抖音评论采集用什么？官方接口、第三方 API、开源爬虫、采集工具 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-comment-scraping/)
- [抖音数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/douyin-data-apis/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)
- [小红书数据接口有哪些？官方开放平台、第三方 API、开源爬虫 4 类方案怎么选（2026）](https://okdata.online/zh/compare/xiaohongshu-data-apis/)
