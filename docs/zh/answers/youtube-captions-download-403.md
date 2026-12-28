网页版：https://okdata.online/zh/answers/youtube-captions-download-403/

# YouTube Data API 的 captions.download 下载别人视频的字幕，为什么报 403？

> YouTube Data API 只允许视频的编辑者下载字幕，别人的视频必然 403。改用什么接口拿这些字幕，费用和代码。

**简短回答：**因为 captions.download 要求调用者对视频有编辑权限，别人上传的视频换什么 OAuth 授权范围都是 403。不属于你的公开视频，可以用 okdata 的 YouTube 视频字幕接口拿带时间戳的字幕文本，每个视频 $0.005，不需要 OAuth，也不用建 Google Cloud 项目。

OAuth 流程做好了，申请了 `youtube.force-ssl` 权限，`captions.list` 也能看到英文字幕轨，可一调 `captions.download` 就是 `403 forbidden`。代码没写错。Google 的 [captions.download 文档](https://developers.google.com/youtube/v3/docs/captions/download)写得很明白：这个方法要求用户对视频有编辑权限。登录了的观众并不是编辑者，所以别人的视频永远下不了。

## 官方 API 允许做什么

| 方法 | 配额消耗 | 能用在别人的视频上吗 |
|---|---|---|
| `captions.list` | 50 单位 | 能，列出字幕轨 |
| `captions.download` | 200 单位 | 不能，只限编辑者 |

列出来只能证明字幕轨存在，拿不到一个字。消耗数字来自 Google 的[配额表](https://developers.google.com/youtube/v3/determine_quota_cost)。

## 任何公开视频都能拿到文字

[YouTube 视频字幕](/zh/apis/youtube/videos/transcript/get/)对有字幕的公开视频都有效，不管是谁上传的。传视频 ID，想要的话再传一个优先语言：

```bash
curl -s -G "https://api.okdata.online/v1/youtube/get/video_transcript" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=dQw4w9WgXcQ \
  -d lang=en
```

返回的对象里有 `video_id`、`lang`、`text`（完整字幕）和 `segments`，每段带 `start`、`end`，单位是秒。这里没有字幕文件格式可选，播放器要 SRT 或 VTT 的话，用分段自己拼。

| 数量 | 费用 |
|---|---|
| 1 个视频 | $0.005 |
| 50 个视频 | $0.25 |
| 1,000 个视频 | $5.00 |

不用配置 OAuth 授权页，不用建 Google Cloud 项目，也不用盯着配额。按调用计费，没有字幕的视频返回 `not_found` 也算一次。

## 和官方字幕文件的区别

- 拿到的是文字和时间，不是带样式的原始字幕文件。
- `lang` 只是偏好，实际拿到哪种语言看返回的 `lang`。
- 返回结果不标明字幕是作者上传的还是自动生成的。
- 只支持公开视频，私享视频拿不到。

## 什么时候用官方 API 更对

- **自己的频道，或者你代运营、有编辑权限的客户频道。** 这时 `captions.download` 能用，给的是原始格式，还能用 `tfmt` 转格式，配额内免费。
- **只想知道有没有字幕轨。** `captions.list` 就能回答，不用下载任何东西。
- **视频根本没有字幕。** 两条路都没用，只能对你有权使用的音频跑 Whisper 之类的语音识别。

批量处理的做法见[视频转文字方案](/zh/solutions/transcripts/)，全部错误码见[错误说明](/zh/docs/errors/)。

## 用到的接口

- [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [用平台官方 API 还是第三方社媒数据接口？](https://okdata.online/zh/answers/official-api-vs-third-party-social-data/)
- [Node.js 智能体（Vercel AI SDK）怎么把 TikTok、YouTube 数据做成工具？](https://okdata.online/zh/answers/node-agent-tiktok-youtube-tools/)
- [怎么用 YouTube 视频字幕做一个 RAG 问答机器人？](https://okdata.online/zh/answers/youtube-transcripts-rag-chatbot/)
- [有没有能让 Claude 读取 TikTok、YouTube 和 X 数据的 MCP 服务？](https://okdata.online/zh/answers/tiktok-youtube-x-mcp-server/)
- [几百个 YouTube 视频的字幕怎么批量下载？](https://okdata.online/zh/answers/bulk-youtube-transcripts/)
- [怎么让 Claude 读懂并总结一个 YouTube 视频？](https://okdata.online/zh/answers/summarize-youtube-video-claude/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [字幕接口](https://okdata.online/zh/roles/transcripts-get/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://stackoverflow.com/questions/41087864
- https://stackoverflow.com/questions/30514097

更新于 2026-11-12
