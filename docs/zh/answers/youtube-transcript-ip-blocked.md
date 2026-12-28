网页版：https://okdata.online/zh/answers/youtube-transcript-ip-blocked/

# youtube-transcript-api 报 IP 被封，服务器上怎么拿 YouTube 字幕？

> youtube-transcript-api 部署到 AWS、GCP、Railway 或 Colab 就报 RequestBlocked。改用 HTTPS 接口取 YouTube 字幕，不用代理池：费用和代码。

**简短回答：**别再让服务器自己的 IP 去请求 YouTube 字幕，改调 YouTube 视频字幕接口（/v1/youtube/get/video_transcript），由 okdata 去取。每份字幕 $0.005，没有字幕的视频返回 not_found，也按这个价计费；不需要住宅代理。

这个坑几乎人人踩过：做了个视频摘要工具，本地跑得好好的，一部署到 AWS、Railway 或者 Colab，第一个请求就报 `RequestBlocked` 或 `IpBlocked`。YouTube 会拒绝大量云服务器 IP 段的字幕请求，库本身改变不了服务器在哪个机房。项目的 issue 里还有人买了轮换代理照样被封。

解决思路很直接：不要再从这台服务器的 IP 去问 YouTube。服务器只调用一个带 key 的 HTTPS 接口，字幕由接口返回。

## 用哪个接口

[YouTube 视频字幕](/zh/apis/youtube/videos/transcript/get/)传 11 位的视频 ID（`id`），可选传优先语言（`lang`）。返回全文，以及带时间的分段，每段有 `start`、`end`（单位秒）和 `text`。

| 数量 | 调用次数 | 费用 |
|---|---|---|
| 1 个视频 | 1 | $0.005 |
| 100 个视频 | 100 | $0.50 |
| 1,000 个视频 | 1000 | $5.00 |

没有字幕的视频返回 `not_found`，也照常计费，所以按视频数算就是这个数；出错后重试的调用另算。

## 直接替换原来的 fetch()

```python
import os, requests

def fetch_transcript(video_id, lang=None):
    params = {"id": video_id, **({"lang": lang} if lang else {})}
    body = requests.get(
        "https://api.okdata.online/v1/youtube/get/video_transcript",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params=params, timeout=60,
    ).json()
    if body["code"] == "not_found":
        return None  # 视频没有字幕，照常计费
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["item"]

t = fetch_transcript("dQw4w9WgXcQ", lang="en")
print(t["lang"], len(t["segments"]), t["text"][:200])
```

如果下游代码按 youtube-transcript-api 的格式读数据，`duration` 用 `end - start` 算出来就行。

## 还要留意的地方

- 传 ID，别传链接。`https://www.youtube.com/watch?v=dQw4w9WgXcQ` 里要传的是 `dQw4w9WgXcQ`。
- 短时间内并发太多，可能碰到 key 的限流。`rate_limited` 不扣费，按 `Retry-After` 等几秒再发。错误码见[错误说明](/zh/docs/errors/)。
- 请求超时的话，带同一个 `Idempotency-Key` 重试；已经完成的结果会原样返回，不会重复扣费。
- 只支持有字幕的公开视频，这里不做语音转文字。

## 哪些情况换条路更好

- 已经买了好用的住宅代理池，量又特别大，继续用 youtube-transcript-api 可能更便宜。
- 只要几十个视频，在家里的宽带上跑这个库，一般不会被封。
- 自己频道的视频，官方 YouTube Data API 可以直接下载字幕文件，因为你有编辑权限。
- 视频本身没有字幕，就只能对你有权下载的音频跑 Whisper 这类语音识别。

更多批量处理的做法见[视频转文字方案](/zh/solutions/transcripts/)。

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

- https://github.com/jdepoix/youtube-transcript-api/issues/511
- https://github.com/jdepoix/youtube-transcript-api/issues/585
- https://github.com/jdepoix/youtube-transcript-api/issues/613

更新于 2026-11-12
