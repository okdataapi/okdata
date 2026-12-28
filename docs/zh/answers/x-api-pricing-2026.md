网页版：https://okdata.online/zh/answers/x-api-pricing-2026/

# 2026 年 X（推特）API 怎么收费？

> 2026 年 X（推特）API 改为按量付费后的价格，读 1 万条帖子、500 个账号分别要多少钱，以及按页计费读取 X 公开数据的另一条路。

**简短回答：**X 从 2026 年 2 月起改为按量付费，没有月度订阅：官方价格页写的是每读一条帖子 0.005 美元、每读一个用户 0.010 美元、每次趋势请求 0.010 美元。只读公开数据的话，okdata 每页约 20 条帖子收 $0.006，1,000 条共 $0.30；查一个账号 $0.0035。

假设你在给一个小工具做预算：每月读 1 万条和自己行业相关的帖子，再查 500 个博主的主页数据。走 X 官方 API，帖子是 50 美元，账号是 5 美元。通过 okdata 读同样的公开数据，帖子要 $3.00（500 页搜索结果），账号要 $1.75。选哪条路，主要看你是只读公开数据，还是还要发帖、发私信、管理自己的账号。

## X 官方现在怎么收

X 在 2026 年 2 月 6 日上线了按量付费：先在开发者后台充值买额度，每次请求按条扣。下面是 2026 年 11 月 12 日 [X 官方价格页](https://docs.x.com/x-api/getting-started/pricing)上的读取价格：

| 官方计费项 | 价格 |
|---|---|
| 读帖子 | 每返回一条 0.005 美元 |
| 读用户 | 每返回一个 0.010 美元 |
| 趋势 | 每次请求 0.010 美元 |
| 读自己账号的数据 | 每条 0.001 美元 |

每个月度账单周期最多读 300 万条帖子，再多就要谈企业版。同一条帖子在同一个 UTC 自然日里重复读取只算一次。按量付费上线时，X 允许已有的 Basic 和 Pro 订阅用户继续使用，但现在的价格页上只剩额度制。新付费账号还能一次性领取最多 70 美元的赠送额度。

## 同样的读取放在这里

| 任务 | X 官方 | okdata |
|---|---|---|
| 搜索拿 1,000 条帖子 | 5.00 美元 | $0.30 |
| 查 500 个账号 | 5.00 美元 | $1.75 |
| 一个国家的趋势，每天一次，连续 30 天 | 0.30 美元 | $0.36 |
| 按链接取一条帖子 | 0.005 美元 | $0.0025 |

[X 帖子搜索](/zh/apis/x/posts/search/)按页计费，每页约 20 条，不按条收。

```bash
curl -G "https://api.okdata.online/v1/x/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query="你的品牌" lang:zh' \
  -d sort=latest
```

## 什么情况下直接给 X 付钱

- 要发帖、回复、发私信或者管理列表。okdata 只读，不能写。
- 主要读自己账号的数据。官方这一项每条 0.001 美元，很便宜。
- 需要实时流、Webhook、粉丝列表，或者需要和 X 签合同。

okdata 只覆盖公开数据的读取：[帖子搜索](/zh/apis/x/posts/search/)、[账号帖子列表](/zh/apis/x/users/posts/list/)、[账号信息](/zh/apis/x/users/get/)、[单条帖子](/zh/apis/x/posts/get/)和[趋势](/zh/apis/x/trends/list/)。不用申请 X 开发者账号，新注册的账户一般自带 $0.20 试用额度，支持支付宝、微信支付和银行卡充值。完整价格见[价格页](/zh/pricing/)。

按任务拆开算的每 1,000 条帖子、回复、账号资料的价格，以及其他几类服务怎么计费，见 [X 数据接口对比](/zh/compare/x-twitter-data-apis/)；各平台同样口径的对比见[帖子这一页](/zh/answers/social-media-posts-cost-per-1000/)。

## 用到的接口

- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) `x.users.get`：$0.0035/条 · 每次最多 $0.35
- [X 趋势](https://okdata.online/zh/apis/x/trends/list/) `x.trends.list`：$0.012/次 · 每页约 30 条榜单
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次

## 更多X（推特）内容

- [X（推特） API](https://okdata.online/zh/apis/x/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [snscrape 抓推特一直报 blocked (404)，有能用的替代吗？](https://okdata.online/zh/answers/snscrape-twitter-blocked-404/)
- [有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？](https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://devcommunity.x.com/t/announcing-the-launch-of-x-api-pay-per-use-pricing/256476
- https://github.com/tweepy/tweepy/issues/2130

更新于 2026-12-18
