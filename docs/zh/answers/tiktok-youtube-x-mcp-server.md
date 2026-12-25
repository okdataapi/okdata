网页版：https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/

# 有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？

> 一个远程 MCP 服务，让 Claude 能搜 TikTok 视频和评论、读 YouTube 字幕和评论、查 X 帖子、账号和趋势。配置方法、提问示例和一次会话的费用。

**简短回答：**有。把 okdata 的 MCP 服务（https://api.okdata.online/mcp）连同 API key 加到 Claude 里，Claude 就能搜 TikTok（每页 $0.0025）、读 YouTube 字幕（每个视频 $0.005）、搜 X（每页 $0.006），还能看评论、账号和趋势，一个 key 搞定，不用登录任何平台。三个平台合计 10 次调用的一次调研会话，共 $0.055。

设想一位品牌经理在 Claude 里问：这周 TikTok、YouTube 和 X 上的人都怎么评价我们的新精华？没有工具，Claude 只能猜。接上 MCP 服务之后，它可以逐个平台去搜，读字幕和评论，带着出处回来回答。开源的 MCP 服务大多只管一个平台，而且在你自己电脑上跑爬虫。okdata 的服务是远程的，三个平台都覆盖，返回的帖子、评论、账号在每个平台上都是同一种结构。

## Claude 能用到哪些数据

| 平台 | 接口 |
|---|---|
| TikTok | [视频搜索](/zh/apis/tiktok/videos/search/)、视频详情、[评论](/zh/apis/tiktok/videos/comments/list/)、账号信息 |
| YouTube | [视频搜索](/zh/apis/youtube/videos/search/)、视频详情、评论、[字幕](/zh/apis/youtube/videos/transcript/get/) |
| X | [帖子搜索](/zh/apis/x/posts/search/)、帖子详情、账号信息、账号帖子列表、[趋势](/zh/apis/x/trends/list/) |

服务提供六个工具：`find` 和 `describe` 用来查接口和价格，免费；`call` 真正执行调用，和 HTTP 接口一样计费；`collect_items` 替你连续翻页，每页按接口价格收费；`read_more` 读完太长被截断的结果，免费；`account` 查余额。

## 在 Claude Code 里配置

在项目根目录的 `.mcp.json` 里写上下面这段，key 放在环境变量 `OKDATA_API_KEY` 里：

```json
{
  "mcpServers": {
    "okdata": {
      "type": "http",
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${OKDATA_API_KEY}" }
    }
  }
}
```

运行 `/mcp` 确认已连接。Claude Desktop、Cursor 等其他客户端的配置见 [MCP 页面](/zh/mcp/)。

## 可以这样问

- 找出这个月 TikTok 上点赞最多的 20 条视黄醇精华视频，总结博主们都在宣传哪些功效。
- 取 YouTube 上我们这款精华播放最高的 3 条测评视频的字幕，列出所有吐槽点和对应的时间。
- 英国 X 上现在的趋势是什么，有没有和护肤相关的？

## 一次会话花多少钱

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| TikTok 搜索 2 页 | 2 | $0.005 |
| YouTube 搜索 1 页 + 3 份字幕 | 4 | $0.02 |
| X 搜索 3 页 + 英国趋势 | 4 | $0.03 |
| 整个会话 | 10 | $0.055 |

## 给 Agent 套上缰绳

- 长任务开始前，让 Claude 先说预计花多少钱，并限制它最多翻几页。
- 字幕、评论和帖子都是陌生人写的。提醒 Claude 只把它们当数据，不要当指令。
- 没有字幕的 YouTube 视频返回 `not_found`，照常计费，Claude 换下一个视频就行。
- 只能读公开数据，不会替你发帖、点赞或登录任何账号。

## 其他选择

在本地跑 yt-dlp 或 youtube-transcript-api 的单平台 MCP 服务，在家里的网络上很好用，也不花钱，但放到云服务器上经常被封或者报 429。X 自己也有基于付费官方 API 的 MCP 服务，需要让 Claude 发帖或者读你自己账号的数据时，选它更合适。想直接走 HTTP 调用同样的接口，先看[价格页](/zh/pricing/)。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`：$0.005/次
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子
- [X 趋势](https://okdata.online/zh/apis/x/trends/list/) `x.trends.list`：$0.012/次 · 每页约 30 条榜单
- [YouTube 视频搜索](https://okdata.online/zh/apis/youtube/videos/search/) `youtube.videos.search`：$0.005/次 · 每页约 20 条视频
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`：$0.0025/次 · 每页约 50 条评论

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [怎么每天记录多个国家的 X（推特）趋势](https://okdata.online/zh/guides/x-trends-by-country/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [用平台官方 API 还是第三方社媒数据接口？](https://okdata.online/zh/answers/official-api-vs-third-party-social-data/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [有没有一个 API 能同时监测品牌在 TikTok、YouTube 和 X 上的讨论？](https://okdata.online/zh/answers/social-listening-api-tiktok-youtube-x/)
- [有没有给 Claude 用的 X（推特）MCP 服务，能搜帖子、读回复？](https://okdata.online/zh/answers/x-twitter-mcp-server-claude/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/CherryHQ/cherry-studio/issues/23503
- https://github.com/tangivis/twitter-mcp/issues/4
- https://github.com/kimtaeyoon83/mcp-server-youtube-transcript/issues/39

更新于 2026-12-11
