网页版：https://okdata.online/zh/answers/pgy-creator-price-image-video/

# 小红书蒲公英达人的图文报价和视频报价是怎么给出的？

> 蒲公英达人分别给图文笔记和视频笔记标价（元），每种都可以开或关。接口怎么返回、null 代表什么，以及怎么和阅读中位数放在一起比较。

**简短回答：**蒲公英上每个达人设两个标价（元）：一个是图文笔记，一个是视频笔记，每种都可以开放或关闭接单。okdata 在 rates 里以 image_note 和 video_note 两项返回，带 price、currency 和 available；蒲公英达人搜索的每条结果都有（每页 $0.045），达人详情也有（$0.045）。

在小红书官方达人广场蒲公英上，一个达人的报价不是一个数。每个达人给合作图文笔记标一个价，给合作视频笔记另标一个价，两种单都可以单独开关。视频笔记通常更贵，但差多少因人而异，也有达人只接其中一种。两个价格如果被塞进表格里同一列“报价”，预算就会算错。下面说明这两个价格是怎么返回的。

## rates 字段

[蒲公英达人搜索](/zh/apis/xiaohongshu/pgy/creators/search/)和[蒲公英达人详情](/zh/apis/xiaohongshu/pgy/creators/get/)都返回 `rates`，最多两项：

| 字段 | 图文笔记 | 视频笔记 |
|---|---|---|
| `type` | `image_note` | `video_note` |
| `name` | `图文笔记` | `视频笔记` |
| `price` | 标价，比如 `9500` | 标价，比如 `16000` |
| `currency` | `CNY` | `CNY` |
| `available` | `true` 开放，`false` 关闭，蒲公英没给状态时为 `null` | 同左 |
| `settlement` | `null`（蒲公英不提供） | `null` |

达人没有标价的那种笔记，不会出现在 `rates` 里。两种都没标价，`rates` 就是 null。

## 报价旁边那些做预算用的数字

- `median_views` 是达人近期日常笔记的阅读中位数，`median_engagements` 是点赞、收藏、评论、分享的互动中位数。用价格除以阅读中位数再乘 1000，就是你自己算的每千次阅读成本。
- 加 `view=full`，`ext.cpm_image` 和 `ext.cpm_video` 是蒲公英自己对两种笔记的 CPM 预估（蒲公英有的话），`ext.sponsored_notes_30d` 是达人近 30 天的合作笔记数。
- 蒲公英达人的 `engagement_rate` 为 null：蒲公英给的是中位数，不是互动率，`meta.unavailable` 里有说明。

## 按价格或按内容形式搜

蒲公英搜索可以用 `sort=lowest_rate` 或 `sort=highest_rate` 按价格排序，排序依据是蒲公英自己的价格口径。`type=image` 或 `type=video` 筛的是以图文或视频为主的达人，跟用哪个价格无关。只给视频笔记做预算，就先筛 `type=video`，再读 `video_note` 那一项。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 20 个达人，带两种报价 | 1 | $0.045 |
| 按价格从低到高翻 10 页 | 10 | $0.45 |
| 25 个入围达人的完整蒲公英资料 | 25 | $1.125 |

## 示例

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/pgy_creators" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=护肤' \
  --data-urlencode 'type=video' \
  --data-urlencode 'followers_min=50000' \
  --data-urlencode 'followers_max=300000' \
  --data-urlencode 'sort=lowest_rate' \
  --data-urlencode 'fields=id,name,followers,median_views,rates'
```

## 限制

- **是标价。**实际付多少，在蒲公英下单时结算，平台费用和打包价也在那时确定。
- **没有受众画像。**粉丝画像和历史合作笔记只在蒲公英后台能看到。
- 达人 ID 就是达人的 24 位小红书用户 ID，可以直接和博主信息、笔记数据关联。
- 蒲公英接口的整体介绍见[蒲公英达人数据 API](/zh/answers/xiaohongshu-pgy-creator-data-api/)；抖音这边对应的内容见[星图报价单的价格含义](/zh/answers/xingtu-rate-card-prices/)；11 个品类的报价中位数见[抖音、小红书达人报价：11 个品类的刊例价](/zh/answers/douyin-xiaohongshu-influencer-rates-2026/)。

## 用到的接口

- [小红书蒲公英达人详情](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`：$0.045/次
- [小红书蒲公英达人搜索](https://okdata.online/zh/apis/xiaohongshu/pgy/creators/search/) `xiaohongshu.pgy.creators.search`：$0.045/次 · 每页约 20 位达人

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书蒲公英的达人数据和报价有 API 吗？](https://okdata.online/zh/answers/xiaohongshu-pgy-creator-data-api/)
- [有没有能拿达人数据和报价的 API？星图、蒲公英、花火怎么一起查](https://okdata.online/zh/answers/chinese-kol-data-rates-api/)
- [抖音星图还是小红书蒲公英：我需要哪边的达人数据？](https://okdata.online/zh/answers/xingtu-vs-pgy-creator-data/)
- [能让 AI 智能体帮我筛选小红书、抖音的达人吗？](https://okdata.online/zh/answers/ai-agent-creator-shortlist/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [小红书蒲公英: Xiaohongshu's official platform for creator and live-stream partnerships](https://pgy.xiaohongshu.com/) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://hashmeta.com/blog/xiaohongshu-influencer-pricing-complete-rate-card-guide-for-brands/
- https://chinafilminsider.com/how-chinese-influencers-calculate-their-fees

更新于 2026-11-20
