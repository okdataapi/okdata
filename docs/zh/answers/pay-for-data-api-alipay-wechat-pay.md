网页版：https://okdata.online/zh/answers/pay-for-data-api-alipay-wechat-pay/

# 社媒数据接口能用支付宝或微信支付充值吗？

> 没有外币信用卡怎么买抖音、小红书数据：支付宝、微信支付或银行卡充值，美元计价，一笔余额能买多少，以及新账户的试用额度。

**简短回答：**可以。okdata 用预充值余额，支付宝、微信支付、银行卡都能充，不需要外币信用卡。价格以美元计，每次最低 $0.00033（约 ¥0.0024）；抖音搜索每次 $0.022，小红书搜索每次 $0.045。余额不过期，新注册的账户一般自带 $0.20 试用额度，可以先试再充。

对国内团队来说，用国外的 API，最难的一步常常是付款。V2EX 上大家互相交流[没有外币卡怎么给 AI 接口充值](https://www.v2ex.com/t/932306)，开源应用的用户也在提需求[希望支持支付宝和微信支付](https://github.com/CherryHQ/cherry-studio/issues/23660)。一个想买抖音、小红书数据的市场团队，不应该先去办一张公司 Visa 卡才能开始。

## 这里怎么付款

- **预充值余额。** 先充值，每次调用从余额里扣这次的价格。没有要取消的订阅。
- **三种付款方式。** 支付宝、微信支付、银行卡。
- **美元计价。** 所有价格都是美元，中文页面会附上大概的人民币金额方便估算。最便宜的一次 $0.00033，约 ¥0.0024。
- **不过期、不用订阅。** 没用完的余额一直留在账户里，$15 起充。
- **试用。** 新注册的账户一般自带 $0.20 试用额度。

需要发票、对公转账或者财务要的其他材料，充值前先发邮件到 hello@okdata.online 沟通。

## 一笔余额能买多少

| 任务 | 接口 | 次数 | 费用 |
|---|---|---|---|
| 抖音关键词搜索 500 次 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | 500 | $11.00 |
| 小红书关键词搜索 500 次 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 500 | $22.50 |
| 一个月每天品牌巡检，两个平台各 5 个关键词 | 两个都用 | 300 | $10.05 |

## 充值后查余额

```bash
curl -s "https://api.okdata.online/v1/account" -H "Authorization: Bearer $OKDATA_API_KEY" | jq '.data.balance, .data.currency'

# 每次调用也会返回这次花了多少、还剩多少
curl -s -G "https://api.okdata.online/v1/douyin/search/videos" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' | jq '.meta.billing'
```

余额不够这次调用时，会直接拒绝并返回 `insufficient_balance`，不扣任何费用；充值后重发即可。

## 其他选择

如果公司本来就有外币卡，也开通了平台官方 API，比如 X 的按量付费额度，那么在官方覆盖的平台上走官方也行。国内的数据看板一般卖年费套餐、走对公转账，适合想直接看现成报告的团队。想在一个地方按量买原始数据，全部价格见[价格页](/zh/pricing/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [能不能给 ChatGPT 接上抖音、小红书的数据？](https://okdata.online/zh/answers/chatgpt-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/CherryHQ/cherry-studio/issues/23660
- https://www.v2ex.com/t/932306

更新于 2026-11-12
