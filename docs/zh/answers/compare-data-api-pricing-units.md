网页版：https://okdata.online/zh/answers/compare-data-api-pricing-units/

# 数据接口有按次、按条、按积分、按流量计费的，怎么放在一起比价？

> 社媒数据报价有按次、按条、按积分、按算力、按代理流量的，统一换算成每 1000 条可用数据的成本再比。换算公式和容易踩的坑。

**简短回答：**全部换算成每 1000 条可用数据要花多少钱。按次计费的，用单价乘以需要的调用次数：okdata 小红书搜索每次 $0.045，约 20 篇，1000 篇是 $2.25。按条计费的，单价乘以 1000，再加上每次运行的固定费用。积分、算力单位、代理流量还要多算一步，最好拿真实任务跑一遍再信估算。

A 家报每次请求 0.02 美元，B 家报每 1000 条结果 1 美元，C 家卖积分，某个爬虫平台按算力加代理流量收费。这些数字没法直接比。能比的只有一个：拿到 1000 条真正能用的数据，总共花多少钱。

## 换算公式

| 报价方式 | 每 1000 条的成本 | 要问清楚的 |
|---|---|---|
| 按次（按页） | 单价 × ⌈1000 ÷ 每页条数⌉ | 一页实际有多少条？空页收不收钱？ |
| 按条 | 单价 × 1000，加上每次运行或启动费 | 什么算一条：回复、重复、广告算不算？ |
| 积分 | 每次消耗积分 × 积分单价 × 次数 | 积分过不过期？不同套餐积分单价一样吗？ |
| 算力单位 | 每次运行的算力 × 单价，加代理和存储 | 我这个规模跑一次一般用多少？ |
| 代理按 GB | 每 1000 页的流量 × 每 GB 价格，加服务器和人力 | 页面有多重？失败重试的比例多高？ |

按计算资源计费的爬虫平台，往往有的爬虫按算力单位、代理和存储收费，有的按每条结果定价，同一个平台可能落在表里两行。代理服务商卖住宅代理，一般按 GB 计流量，带视频预览的页面比纯文字页面重得多。

## 放到这张表里的 okdata

大多数接口按次计费，每个接口旁边都直接标了每 1000 条的成本：[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)是 $2.25，[TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/)是 $0.05。只有一个接口按条计费：[公众号搜索](/zh/apis/wechat_mp/accounts/search/)按返回的账号数收费，每个 $0.064，每次至少按 1 个算，最多 $0.64。每次返回都写明了这次扣了多少：

```bash
curl -s -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=36氪' | jq '.meta.billing, (.data.items | length)'
```

## 最容易让比价失真的几处

- **可用条数。** 如果某家返回的数据有三分之一是翻页重叠出来的重复，它真实的千条成本要高出 50%。
- **失败计不计费。** 问清楚失败请求、超时、被拦截的页面收不收钱。用代理的话，成功失败流量费都照付。
- **字段全不全。** 便宜的结果如果没有点赞数或全文，你可能还得再花一笔更贵的钱去补。
- **你的时间。** 按算力、按流量计费，平台一改版，修的活儿都是你的。

最稳妥的办法：把入围的几家放在同一个 1000 条的任务上各跑一遍，用实际账单除以可用条数。这里每个接口的千条成本都在[价格页](/zh/pricing/)上。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [社媒数据接口服务商那么多，怎么挑？](https://okdata.online/zh/answers/choose-social-media-data-api-vendor/)
- [数据接口调用失败或者没搜到结果，要扣钱吗？](https://okdata.online/zh/answers/failed-api-calls-charged-refund/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)

## 资料来源

- [okdata 文档：计费（按次、按条、哪些不扣费）](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)
- [okdata 价格表（prices.json）：每个接口的计费单位、单价、最低和单次上限](https://okdata.online/prices.json) (读取于 2026-11-12)

更新于 2026-11-12
