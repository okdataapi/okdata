网页版：https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/

# 有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？

> 一个 key 搜 TikTok 视频和 X 帖子，按次付费、不用包月：播放、点赞、评论和作者都是 JSON，HTTP 或 MCP 都能调，适合出海营销和 AI 智能体。

**简短回答：**有。okdata 社媒数据 API 按次卖 TikTok 和 X 的公开数据，不用订阅，也不用申请开发者权限：TikTok 视频搜索一次 $0.0025，X 帖子搜索一次 $0.006，按链接读单条视频或帖子是 $0.0025 和 $0.0025。一个关键词两边各搜一次共 $0.0085，同一个 key 写脚本或接 AI 智能体（MCP）都能用。

做出海的团队用 TikTok 和 X 数据，往往是一阵一阵的：这周查一次投放效果，下个月给客户做个竞品报告，或者让 AI 助手在有人问的时候现查。按最忙那周买包月，其余时间都在浪费；官方渠道又要排队审核、分档收费。按次付费更合适：搜几次付几次，不用就不花钱。

## 一个 key 能拿什么

| 需求 | 接口 | 价格 |
|---|---|---|
| 按关键词搜 TikTok 视频，每页约 30 条 | [TikTok 视频搜索](/zh/apis/tiktok/videos/search/) | $0.0025 |
| 按关键词搜 X 帖子（支持搜索语法），每页约 20 条 | [X 帖子搜索](/zh/apis/x/posts/search/) | $0.006 |
| 按链接读一条 TikTok 视频：播放、点赞、评论、分享 | [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | $0.0025 |
| 按链接读一条 X 帖子：浏览、点赞、回复、转发 | [X 帖子详情](/zh/apis/x/posts/get/) | $0.0025 |
| 账号资料和粉丝数 | [TikTok 用户](/zh/apis/tiktok/users/get/)、[X 用户](/zh/apis/x/users/get/) | $0.0025、$0.0025 |

两边返回的字段是同一套：`text`、`published_at`、`author`，以及 `metrics.views`、`likes`、`comments`，一份解析代码就够了。

## 实跑一次：同一个词，两边说的不是一回事

2026 年 11 月 30 日在两边搜了「stanley cup」，TikTok 按点赞排，X 按热门排，两次调用花了 $0.004。

| | TikTok | X |
|---|---|---|
| 返回条数 | 30 | 20 |
| 排第一的 | 一位博主晒 50 个 Stanley 保温杯 | 佛罗里达美洲豹队「卫冕斯坦利杯」 |
| 数据 | 播放 32,239,978，点赞 3,775,971 | 浏览 3,220,283，点赞 30,623 |

在 TikTok 上，Stanley 是网红保温杯；在 X 上，Stanley Cup 是北美冰球联赛的总冠军奖杯。跨平台盯品牌或话题时，先看一页结果再收紧关键词（比如 `stanley tumbler`，或在 X 上加 `-nhl`），再开始统计。

## 预算怎么算

每天在两边各查 5 个关键词是 10 次调用，一天 $0.085。每周把 200 条在追的视频和帖子重读一遍是 $0.50。翻页就是带 cursor 再调一次，需要多深就翻多深。

## 接进 AI 智能体

在 Claude、Cursor、扣子或 Dify 里加上 okdata 的 MCP，直接问「这个月 TikTok 上关于 stanley cup 最火的视频有哪些，X 上大家怎么说」，智能体会自己选接口，并告诉你每次花了多少。注册送试用额度。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.users.get`：$0.0025/条 · 每次最多 $0.25

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [2026 年 X（推特）API 怎么收费？](https://okdata.online/zh/answers/x-api-pricing-2026/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-30）：

- https://okdata.online/apis/tiktok/videos/search/
- https://okdata.online/apis/x/posts/search/

更新于 2026-11-30
