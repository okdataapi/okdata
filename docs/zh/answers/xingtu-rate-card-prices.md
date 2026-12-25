网页版：https://okdata.online/zh/answers/xingtu-rate-card-prices/

# 抖音星图报价单上的价格分别是什么意思？

> 星图报价单按合作形式列出价格（元）、是否接单和结算方式。每个字段什么意思、CPM 是怎么来的，以及报价单不包含什么。

**简短回答：**报价单的每一行是达人在星图上卖的一种合作形式，主要是植入视频和定制视频，附带标价（元）、现在是否接单和结算方式。okdata 的星图达人报价接口返回全部行，每次 $0.045；星图达人搜索结果里已经带了这两项主要报价，每页 $0.005。

巨量星图是抖音官方的达人商业合作平台，入驻达人都有一张报价单：卖哪几种合作内容、各自多少钱、现在接不接单。报价单不长，但有几个地方经常被看错：价格是达人的标价，不是最终账单；两行视频报价是两种不同的合作，虽然星图原始字段名看起来像视频时长；某一行有价格也可能是关闭状态。下面把字段和星图页面上的内容一一对上。

## 报价单的每一行

[抖音星图达人报价](/zh/apis/douyin/xingtu/creators/rates/get/)返回 `rates`，每种合作形式一项：

| 字段 | 含义 | 例子 |
|---|---|---|
| `type` | 统一后的类型：`integrated_video`、`custom_video` 或 `other` | `custom_video` |
| `name` | 星图自己的叫法 | `定制视频` |
| `price` | 标价，币种见下一行 | `18000` |
| `currency` | 星图一律是 `CNY` | `CNY` |
| `available` | 达人现在接这种单就是 `true` | `false` |
| `settlement` | 星图的结算方式原文 | `固定价格` |

大致来说，植入视频是把你的产品放进达人平时拍的那类视频里，定制视频是围绕你的需求单独拍一条，具体包含什么在下单时约定。达人卖的其他东西，比如共创类任务，会以 `type: other` 返回，`name` 用星图的原名。加 `view=full` 时，`ext.original_prices` 按同样顺序列出每一行的星图原价；原价高于 `price`，说明正在打折。`industries` 是星图给达人标注的行业。

## 搜索结果里的两个价格

[抖音星图达人搜索](/zh/apis/douyin/xingtu/creators/search/)只在 `rates` 里给植入视频和定制视频两个价格。星图这两个原始字段至今还按视频时长命名（`price_20_60` 和 `price_60`），okdata 把它们对应到报价单上的名称。加 `view=full`，搜索结果还多三个做预算用的数字：

- `ext.expected_views`：星图预估一条合作视频的播放量。
- `ext.cpm_integrated` 和 `ext.cpm_custom`：价格除以预估播放量再乘 1000。一条 12000 元的植入视频、预估播放 40000，CPM 就是 300 元。

这些是星图的预估，拿来给达人排序很好用，但不是投放保证。

| 查询 | 调用次数 | 费用 |
|---|---|---|
| 一张完整报价单 | 1 | $0.045 |
| 20 个达人的主要报价 | 1 | $0.005 |
| 候选名单里 30 个达人的完整报价单 | 30 | $1.35 |

## 示例

```bash
curl -G "https://api.okdata.online/v1/douyin/get/xingtu_creator_rate" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7319408823615047720' \
  --data-urlencode 'view=full'
```

`id` 是搜索结果里的星图达人 ID，不是抖音账号 ID，也不是 sec_uid。

## 限制

- **是标价，不是账单。**平台费用、折扣和打包价，都在星图里下单时结算。
- **`available: false`** 表示达人列了这项合作，但现在不接。做预算时把这几行去掉。
- **没有受众数据。**粉丝的年龄、性别、城市分布和历史合作订单，只在星图后台能看到。
- 星图上没有报价单的 ID 返回 `not_found`，这次调用照常计费。
- 给整张名单批量查价，见[批量查星图达人报价](/zh/answers/xingtu-creator-rates-bulk/)；跨抖音和小红书按每千次播放的价格给达人排序，见[按粉丝区间和价格筛达人](/zh/answers/creator-shortlist-followers-price/)；11 个品类的报价中位数见[抖音、小红书达人报价：11 个品类的刊例价](/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)。

## 用到的接口

- [抖音星图达人报价](https://okdata.online/zh/apis/douyin/xingtu/creators/rates/get/) `douyin.xingtu.creators.rates.get`：$0.045/次
- [抖音星图达人搜索](https://okdata.online/zh/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`：$0.005/次 · 每页约 20 位达人

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音星图达人数据有接口吗？官方开放平台和第三方各能拿到什么](https://okdata.online/zh/answers/xingtu-creator-data-api/)
- [怎么批量查抖音星图达人报价？](https://okdata.online/zh/answers/xingtu-creator-rates-bulk/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [怎么按粉丝区间和报价筛选抖音、小红书达人？](https://okdata.online/zh/answers/creator-shortlist-followers-price/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [巨量星图 (Xingtu), Douyin's official creator marketing platform](https://www.xingtu.cn/) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.feishu.cn/content/7300803868723167234
- https://chinafilminsider.com/how-chinese-influencers-calculate-their-fees

更新于 2026-11-20
