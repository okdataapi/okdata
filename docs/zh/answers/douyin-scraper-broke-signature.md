网页版：https://okdata.online/zh/answers/douyin-scraper-broke-signature/

# 抖音爬虫的签名又失效了，是继续修还是换数据接口？

> 抖音爬虫卡在 a_bogus、msToken 或接口下线时：继续修要付出什么，同样的搜索、详情、评论任务按次付费要多少钱，以及怎么决定。

**简短回答：**团队里有人乐意逆向抖音的网页签名、而且采集量非常大，就修；这周就要拿到数据，就换。okdata 上同样的任务不用签名也不用 Cookie：抖音搜索每次 $0.022，按分享链接取视频每次 $0.0025，评论每页约 20 条、$0.0025。

抖音网页端的接口要求请求带签名和一组 Cookie，抖音一更新前端 JS，这两样就跟着变，开源项目往往一起挂。有个下载项目的用户直接问是不是不维护了，换了 Cookie 也解析不了；另一个工具则发现抖音的某个数据接口[已经下线](https://github.com/jackwener/OpenCLI/issues/2197)。这种问题很少一行代码能修好，修好之后下一次失效也只是时间问题。

## 继续修，要付出什么

- 一个能读混淆 JS、把签名算法重新实现出来的人，往往要好几天。
- 新的 Cookie；量大的话，还要没被风控盯上的账号和代理。
- 抖音每改一次就重来一遍，而且不会提前通知。

对采集量极大、或者把采集当核心技术来做的团队，这是合理的投入。对周五就要交的营销报告来说，这是最贵的选项。

## 换接口，同样的任务多少钱

| 任务 | 接口 | 价格 |
|---|---|---|
| 关键词搜索 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | 每页约 7 条，$0.022 |
| 用分享链接取一个视频 | [抖音视频详情](/zh/apis/douyin/videos/get/) | $0.0025 |
| 评论 | [抖音视频评论](/zh/apis/douyin/videos/comments/list/) | 每页约 20 条，$0.0025 |
| 账号的作品 | [抖音账号作品列表](/zh/apis/douyin/users/videos/list/) | 每页约 20 条，$0.0025 |

一份周报，20 次搜索、100 个视频详情、200 页评论，合计 $1.19。

```bash
# v.douyin.com 分享链接直接传；你这边不用管 a_bogus、msToken、ttwid
curl -G "https://api.okdata.online/v1/douyin/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://v.douyin.com/xxxxxx/'
```

## 换之前想清楚

- 只有公开数据。爬虫以前通过登录态读到的东西，比如你自己账号的后台数据，这里拿不到。
- 抖音页面上不公开显示的数字返回 null，`meta.unavailable` 会注明；这次调用仍是正常返回，照常计费。
- 平台出问题时，返回 `fetch_failed` 或 `busy`，请求到了平台的照常计一次费，稍后重试即可。修的活儿不再是你的。

## 官方的路

抖音开放平台走的是 [账号主人授权的 OAuth 权限](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-permission/get-access-code)。如果你只需要愿意授权给你应用的账号的数据，比如自家品牌号，就用它。要看别人账号的公开数据，可以参考[竞品监测](/zh/solutions/competitor-monitoring/)里的做法。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [抖音视频和评论每 1,000 条多少钱？官方接口、按次 API 和爬虫平台怎么算](https://okdata.online/zh/answers/douyin-api-cost-per-1000/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/jackwener/OpenCLI/issues/2197

更新于 2026-11-12
