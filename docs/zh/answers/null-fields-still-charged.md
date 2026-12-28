网页版：https://okdata.online/zh/answers/null-fields-still-charged/

# 社媒接口返回的部分字段是空的，这样也要付钱吗？

> 微博、TikTok、公众号文章的播放、分享或点赞为什么会返回 null，meta.unavailable 怎么逐个说明原因，以及为什么字段为空的调用照样计费。

**简短回答：**字段为空，要么是平台本身不公开这个数，要么是这个接口暂时取不到；okdata 每次返回都会列出这些字段，并注明是哪一种原因。调用本身是成功的，所以照常计费，比如微博搜索每页 $0.0025。围绕某个指标做报告之前，先做一次测试调用，看看这份清单。

报表模板里有一列分享数，结果一半是空的。先别急着怪数据，看看原因。用爬虫工具的人经常反馈数据缺失，原因通常就两种，okdata 在每次返回里都会写明。

## 两种原因

`meta.unavailable` 把每个为 null 的字段对应到一个原因：

- **`platform`**：平台对谁都不公开这个数，任何接口都拿不到。微博不像抖音那样展示分享和收藏，TikTok 的帖子没有标题。
- **`capability`**：平台在某处展示了，但这个接口暂时取不到，以后可能会变。公众号文章的阅读数就是值得先查一下的例子。

各平台的帖子、账号、评论用同一套字段名，缺的数就是 null，不会少一个键把你的解析代码弄崩。

```bash
curl -s -G "https://api.okdata.online/v1/weibo/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=新品发布' | jq '.meta.unavailable'
# 例如 {"metrics.shares": "platform", "metrics.favorites": "platform", "title": "platform"}
```

## 要不要付钱

要。调用完成了，平台能提供的数据都返回了。价格按次算，不按字段算：

| 接口 | 价格 |
|---|---|
| [微博搜索](/zh/apis/weibo/posts/search/) | 每页 $0.0025 |
| [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | 每条 $0.0025 |
| [公众号文章详情](/zh/apis/wechat_mp/articles/get/) | 每篇 $0.022 |

错误也一样。内容不存在返回 `not_found`，读取失败返回 `fetch_failed`，只要请求到了平台，都照常计一次费；参数错误这类还没请求平台就被拦下的才不扣费。

## 别为拿不到的数付钱

1. 大任务开跑前，先调一次，看 `meta.unavailable`。报告依赖的指标如果在里面，就改报告或换平台，别在调用量上硬加。
2. 看接口页面，上面列了每个接口返回哪些字段。
3. 通过 [MCP](/zh/mcp/) 接入的智能体，可以先免费调用 `describe` 看字段，再决定调不调。
4. 用 `fields=` 去掉不需要的列。模型读结果时能省 token，调用费不变。

## 什么时候该换数据来源

`platform` 类的数字只有账号主人能在平台后台看到。自家账号，就去后台看。别人的账号，就挑各平台都公开的指标来比，比如点赞和评论数。按这个思路做跨平台对比，可以参考[内容研究](/zh/solutions/content-research/)。

## 用到的接口

- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子
- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)

## 资料来源

- [okdata 文档：请求与返回（meta.unavailable）](https://okdata.online/zh/docs/requests/) (读取于 2026-11-12)
- [okdata 文档：计费（哪些不扣费）](https://okdata.online/zh/docs/billing/) (读取于 2026-11-12)

更新于 2026-11-12
