网页版：https://okdata.online/zh/answers/douyin-cookie-expired/

# 抖音工具老提示 Cookie 失效，怎样才能不再依赖 Cookie？

> 为什么抖音下载器和爬虫总让你更新 Cookie，为什么采几十个账号就开始报错，以及只用 API key 读取抖音公开数据的办法。

**简短回答：**抖音把网页请求和登录 Cookie 以及 msToken、ttwid 这类令牌绑在一起，它们会过期，还会按账号限频，所以工具跑一阵就提示更新 Cookie。okdata 只用 API key 读取抖音公开数据，不用你的 Cookie：账号作品每页约 20 条，$0.0025 一次；50 个账号各取最新作品共 $0.125。

“响应内容不是有效的 JSON 数据，请尝试更新 Cookie！”用开源工具采过抖音数据的人，多半见过类似的提示。从浏览器里复制一份新 Cookie 贴进去，又能用了，撑到第二天；或者采到第 35 个博主左右，账号被限一个小时。有时整个登录身份一下子全部失效，只能重新登录。如果要的是公开数据，完全可以不要 Cookie，改用 key 调 API。

Cookie 只是其中一部分。抖音网页接口还要 `msToken`、`ttwid`、`s_v_web_id` 这些按自己节奏轮换的令牌，而且会对每个登录账号限频。基于你的 Cookie 做的工具，这些问题一个都躲不掉。

## 不用 Cookie 读公开数据

如果你要的是公开账号和视频的数据，而不是自己的点赞和收藏，一个 API key 就够了。okdata 在自己这边处理抖音的访问，返回 JSON：

- [抖音账号信息](/zh/apis/douyin/users/get/)：按主页链接或 sec_uid 查粉丝、获赞、作品数。
- [抖音账号作品列表](/zh/apis/douyin/users/videos/list/)：账号的视频，从新到旧，带点赞、评论、分享和收藏。
- [抖音视频详情](/zh/apis/douyin/videos/get/)：按链接或 ID 查单条视频。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 50 个博主：账号信息 + 最新作品 | 100 | $0.25 |
| 50 个博主，各翻 5 页作品 | 250 | $0.625 |
| 按链接查 1,000 条视频 | 1,000 | $2.50 |

没有按账号的限频要绕：限制的只是你这个 key 的请求速率，写在 `X-RateLimit-*` 响应头里。

## 示例

```bash
curl -G "https://api.okdata.online/v1/douyin/list/user_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=MS4wLjABAAAA...' \
  --data-urlencode 'fields=id,text,published_at,metrics.likes,url'
```

## 这替代不了的

- **视频文件。**API 返回的是视频的数据和它在抖音上的链接，不是可下载的 MP4。要归档视频文件，还是得用带 Cookie 的下载工具。
- **你自己账号的数据：**喜欢的视频、收藏夹、私密作品。这些只在你的登录态后面。
- 别人视频的**播放量**，抖音不公开。

## 如果继续用基于 Cookie 的工具

继续用 TikTokDownloader 或 Douyin_TikTok_Download_API 的话：用小号，博主之间停一停，固定从同一个浏览器配置里刷新 Cookie，并且做好定期重来的准备。要定期跟踪大量博主，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [怎么获取一个抖音账号发布的全部视频？](https://okdata.online/zh/answers/douyin-creator-all-videos/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/jiji262/douyin-downloader/issues/191
- https://github.com/yt-dlp/yt-dlp/issues/16867

更新于 2026-11-12
