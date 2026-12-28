网页版：https://okdata.online/zh/answers/yt-dlp-not-a-bot-subtitles/

# yt-dlp 提示要登录确认不是机器人，不用 Cookie 怎么拿 YouTube 字幕？

> yt-dlp 在 VPS 上被人机验证拦住时，改用接口获取 YouTube 字幕和视频信息，不用 Cookie，也不拿账号冒险。费用、代码和限制。

**简短回答：**只要文字和数据的话，干脆别下载：okdata 的 YouTube 视频字幕接口返回带时间戳的字幕，$0.005；YouTube 视频详情返回标题、简介、标签、播放和点赞，$0.005。不用 Cookie，不用登录账号，请求也不从你服务器的 IP 发出。

一个每晚跑的任务，在 VPS 上执行 `yt-dlp --write-auto-subs --skip-download`，给研究语料收字幕。某天早上，所有视频都报 *Sign in to confirm you're not a bot*。常见的解法是加 `--cookies-from-browser`，可 yt-dlp 的维护者自己都讨论过，要提醒用户这些 Cookie 对应的账号可能被封。为了拿字幕把一个真实的 Google 账号押上去，不划算。

大多数字幕任务其实用不到视频文件，要的只是文字和几项视频信息，这两样都不用下载就能拿到。

## yt-dlp 的输出分别用什么替代

| yt-dlp 给的 | 换成 | 价格 |
|---|---|---|
| `.vtt` / `.srt` 字幕 | [YouTube 视频字幕](/zh/apis/youtube/videos/transcript/get/) | $0.005 |
| `title`、`description`、`tags`、`view_count`、`like_count`、`duration` | [YouTube 视频详情](/zh/apis/youtube/videos/get/) | $0.005 |
| 两样都要，100 个视频 | 200 次调用 | $1.00 |

视频详情里，标签放在 `hashtags` 字段。加 `view=full` 能拿到 `ext.duration_ms` 时长。

请求发到 okdata，你的 VPS 不再直接访问 YouTube，所以你这边不会再碰到人机验证，也不用维护 Cookie 和代理。平台偶尔出问题时返回 `fetch_failed`，请求到了平台的照常计一次费，隔一会儿重试即可，重试是一次新的调用；24 小时内带同一个 Idempotency-Key 重发已经成功的请求，不会重复收费。

## 照 yt-dlp 的样子写出 .vtt 文件

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def ts(sec):
    ms = int(round(sec * 1000))
    return f"{ms // 3_600_000:02}:{ms // 60_000 % 60:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"

def save_vtt(video_id, lang="en"):
    body = requests.get(f"{API}/youtube/videos/transcript/get", headers=H,
                        params={"id": video_id, "lang": lang}, timeout=60).json()
    if body["code"] != "ok":
        print(video_id, body["code"])  # not_found 表示没有字幕，照常计费，跳过即可
        return
    t = body["data"]["item"]
    cues = [f"{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}" for s in t["segments"]]
    with open(f"{video_id}.{t['lang']}.vtt", "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n" + "\n\n".join(cues) + "\n")

save_vtt("dQw4w9WgXcQ")
```

## 放弃了什么

- 拿不到媒体文件。任务要的是视频或音频本身，这条路替代不了 yt-dlp。
- 每次调用返回一条字幕轨，视频有你指定的 `lang` 就优先给那种语言，以返回的 `lang` 为准。
- 不区分作者上传的字幕和自动字幕。
- 没有字幕的视频返回 `not_found`，照常计费；这里不做语音转文字。
- 这个接口只收 `id`，不收链接。

## 哪些时候还是 yt-dlp 合适

- 必须要媒体文件。换到家里的网络上跑 yt-dlp，或者接受 Cookie 的风险，用一个小号。
- 量小、偶尔跑，从住宅 IP 发请求一般能通过验证。
- 自己频道的字幕，从 YouTube Studio 或官方 Data API 拿就行，视频本来就是你的。

整批视频的做法和费用见[视频转文字方案](/zh/solutions/transcripts/)。

## 用到的接口

- [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`：$0.005/次
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.005/次

## 更多YouTube内容

- [YouTube API](https://okdata.online/zh/apis/youtube/)
- [怎么导出某个话题下所有 YouTube 视频的评论](https://okdata.online/zh/guides/youtube-comments-export/)
- [怎么按关键词搜 YouTube 视频并拿到字幕](https://okdata.online/zh/guides/youtube-video-transcript/)
- [怎么让 Claude 读懂并总结一个 YouTube 视频？](https://okdata.online/zh/answers/summarize-youtube-video-claude/)
- [用平台官方 API 还是第三方社媒数据接口？](https://okdata.online/zh/answers/official-api-vs-third-party-social-data/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [Node.js 智能体（Vercel AI SDK）怎么把 TikTok、YouTube 数据做成工具？](https://okdata.online/zh/answers/node-agent-tiktok-youtube-tools/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [字幕接口](https://okdata.online/zh/roles/transcripts-get/)
- [YouTube 热门游戏：今日榜单](https://okdata.online/zh/tools/hot-search/youtube/games/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/yt-dlp/yt-dlp/issues/15106
- https://github.com/yt-dlp/yt-dlp/issues/13831
- https://github.com/Panniantong/Agent-Reach/issues/774

更新于 2026-11-12
