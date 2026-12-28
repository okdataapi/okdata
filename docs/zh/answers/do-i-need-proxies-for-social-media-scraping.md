网页版：https://okdata.online/zh/answers/do-i-need-proxies-for-social-media-scraping/

# 爬抖音、TikTok 一定要买代理 IP 吗？要花多少钱？

> 为什么抖音、TikTok 爬虫最后都要上住宅代理，按 GB 计费的代理怎么折算成每 1000 条数据的成本，以及不用代理、按次付费拿同样数据要多少钱。

**简短回答：**如果是自己爬抖音或 TikTok，量稍微大一点，基本都要：服务器 IP 很快会被封，住宅代理按 GB 卖流量。用 okdata 则完全不需要代理：TikTok 搜索 1000 条视频 $0.085，抖音搜索 1000 条 $3.146，抖音评论 1000 条 $0.125，参数错误这类还没请求平台就被拦下的调用不收费。

各个论坛上的剧情都差不多：爬虫在笔记本上跑得好好的，一搬到云服务器，几个小时内就开始出验证码、返回空数据、被封。机房 IP 段平台一眼就能认出来。下一步通常是买住宅代理池，然后就会出现 V2EX 上[这种帖子：请教爬虫代理方案，成本太高了](https://www.v2ex.com/t/1076743)。

## 代理价格怎么折算成每条数据的成本

住宅代理大多按流量卖，代理服务商的套餐基本按 GB 标价。要和接口比，先算这个：

每 1000 条的成本 =（每 1000 条消耗的流量 ÷ 成功率）× 每 GB 价格

实际数字通常比第一次估的更难看，原因有三个：

- **页面重量。** 无头浏览器打开视频流页面，会把用不上的图片和预览一起拉下来，这些流量都要付钱。
- **失败。** 被拦截、出验证码的页面照样消耗流量。成功率 70% 的话，每个页面大约要付 1.4 次的钱。
- **IP 轮换。** 跑到一半代理过期，需要重试逻辑；开源爬虫的用户就问过代理过期后没有重试机制这个问题。

再加上服务器、账号，以及调这些东西花掉的时间。

## 不用代理，拿同样的数据

| 数据 | 接口 | 每次 | 每 1000 条 |
|---|---|---|---|
| TikTok 关键词视频 | [TikTok 视频搜索](/zh/apis/tiktok/videos/search/) | $0.0025 | $0.085 |
| TikTok 评论 | [TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/) | $0.0025 | $0.05 |
| 抖音关键词视频 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | $0.022 | $3.146 |
| 抖音评论 | [抖音视频评论](/zh/apis/douyin/videos/comments/list/) | $0.0025 | $0.125 |

你的服务器只需要带着 key 访问一个 HTTPS 地址。封禁、验证码、IP 轮换都不用你处理。请求到了平台的调用，出错也照常计费；参数错误这类被拦下的不扣费。

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' --data-urlencode 'sort=latest'
```

## 什么时候自建代理池还是划算

每月采几百万页、需要的页面不在这份目录里，或者本来就有采集团队，自己的代理池摊到每页可能更便宜。决定之前，先把一周的成功率测出来，这个数对总价影响最大。规模小、节奏稳定的任务，比如[趋势研究](/zh/solutions/trend-research/)，按次付费、什么都不用轮换，通常更省。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.v2ex.com/t/1076743

更新于 2026-11-12
