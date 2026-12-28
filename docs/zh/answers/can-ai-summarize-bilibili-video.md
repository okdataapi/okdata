网页版：https://okdata.online/zh/answers/can-ai-summarize-bilibili-video/

# ChatGPT 或 Claude 能总结 B 站视频吗？（2026）

> 让 AI 总结 B 站视频：先按 BV 号取字幕，再加上标题、数据和评论。每一步花多少钱，以及 AI 字幕的错字和时长问题。

**简短回答：**能，前提是先把视频里说的话变成文字。大模型总结的是文字：通过 okdata 的 [B站视频字幕](/zh/apis/bilibili/videos/transcript/get/)，按 BV 号取视频字幕（UP 主上传的或 B 站 AI 生成的），每次 $0.005；再加上标题、简介和数据（视频详情每次 $0.0025）和评论（每页 $0.0025）。没有字幕的视频取不到文字稿。

把 B 站链接贴给 ChatGPT 或 Claude，让它总结，结果通常是两种：要么说打不开这个页面，要么把它能读到的那点文字总结一遍，而那点文字很少是视频里说的话。大模型总结的是文字。关键在于，关于这个视频，它能拿到哪些文字。

## 通过 okdata，AI 能读到什么

接上 [MCP 服务](/zh/mcp/)，或者在自己的代码里调接口，模型能读到：

| 来源 | 模型拿到什么 | 费用 |
|---|---|---|
| [B站视频详情](/zh/apis/bilibili/videos/get/) | 标题、简介（`text`）、发布时间、UP 主、播放、点赞、收藏、分享、评论数；加 `view=full` 还有投币、弹幕数、时长和分区 | $0.0025 |
| [B站视频字幕](/zh/apis/bilibili/videos/transcript/get/) | 视频里说的话：全文 `text` 和带时间的 `segments`，来自 UP 主字幕或 B 站 AI 字幕 | $0.005 |
| [B站视频评论](/zh/apis/bilibili/videos/comments/list/) | 每页约 20 条评论，按最热或最新，带点赞、回复数和 IP 属地 | 每页 $0.0025 |

靠这些，能做出一份不错的“包装与反响”总结：UP 主自己说视频讲什么，数据表现怎么样，观众在夸什么、争什么、问什么。有的简介里列了分段目录，热评有时也会把要点复述一遍。加上字幕，才撑得起一份忠实于视频内容的总结。2026 年 11 月 27 日我们取了 8 个热门 AI 编程教程的字幕，8 个都有，全是 B 站 AI 字幕，一个要等 16 到 26 秒；“Claude Code”在字幕里一次都没写对，被写成“cloud code” 58 次。交给模型前说一句“字幕是语音识别的”，再给一张专有名词对照，总结会准很多。还有一个视频标题写 22 分钟，字幕只到第 4 分钟，拿到后用最后一段的时间和视频时长对一下。

## 视频里讲的内容从哪来

- **okdata 的字幕接口。**上面那张表里的 B站视频字幕，不用登录，按次计费。视频没有字幕时按找不到处理。
- **B 站自己的 AI 总结。**网页版播放器下方，部分视频有“AI 视频总结”按钮，给出带时间点的提纲。少数派的一篇文章提到，这个按钮不是每个视频都能用。
- **字幕。**有些视频带 CC 字幕或 AI 字幕，但 yt-dlp 的 B 站提取器会提示，部分字幕只有登录后才能获取，这时工具就得用你的账号 cookie。BibiGPT 这类总结工具也一直在跟着 B 站字幕接口的变化改。过去记录这些接口的 bilibili-API-collect，2026 年 1 月收到 B 站委托的律师函后已经关停，bilibili-api 库也贴出了类似的告知。
- **自己转写。**yt-dlp 支持 B 站。对你有权处理的视频，下载音频，用 Whisper 在本地转成文字，再交给模型。

## 示例

通过 MCP，可以这样跟它说：“读一下 B 站视频 BV17x411w7KC 的详情和最热的 60 条评论，总结 UP 主说这个视频讲了什么、数据表现如何、观众在哪些点上意见一致、哪些有分歧。明确说明你没有看过视频本身。”智能体会调 4 次接口，共 $0.01。

自己写代码的话：

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f'{body["code"]}: {body["message"]}')
    return body

bv = "BV17x411w7KC"
v = call("/v1/bilibili/get/video", id=bv, view="full")["data"]["item"]
comments, cursor = [], None
for _ in range(3):
    page = call("/v1/bilibili/list/video_comments", id=bv, sort="hot",
                fields="text,likes", **({"cursor": cursor} if cursor else {}))
    comments += page["data"]["items"]
    if not page["page"]["has_more"]:
        break
    cursor = page["page"]["next_cursor"]

context = (f"标题：{v['title']}\n简介：{v['text']}\n"
           f"播放 {v['metrics']['views']}，点赞 {v['metrics']['likes']}，投币 {v['ext']['coins']}\n"
           "热评：\n" + "\n".join(f"[{c['likes']}] {c['text']}" for c in comments))
# 把 context 连同你的总结要求一起发给你选的模型。
```

## 限制

- 一定要告诉模型它没看过什么。用标题和评论拼出来的总结，语气和用文字稿做出来的一样笃定。
- 评论来自互动最积极的那部分观众，不代表全部观众。
- 视频已删除或设为私密时返回 `not_found`，这次调用照常计费。

YouTube 视频有字幕可用，做法见[怎么让 Claude 读懂并总结 YouTube 视频](/zh/answers/summarize-youtube-video-claude/)。

## 用到的接口

- [B站视频字幕](https://okdata.online/zh/apis/bilibili/videos/transcript/get/) `bilibili.videos.transcript.get`：$0.005/次
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [怎么抓取 B 站视频下面的评论？](https://okdata.online/zh/answers/bilibili-video-comments-api/)
- [B 站的 mid（UID）是什么，从哪里拿到？](https://okdata.online/zh/answers/bilibili-mid-uid/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [B站热门榜有接口吗？](https://okdata.online/zh/answers/bilibili-popular-board-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [字幕接口](https://okdata.online/zh/roles/transcripts-get/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

- [yt-dlp 的 B 站提取器：部分字幕需要登录才能获取](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/bilibili.py) (读取于 2026-11-12)
- [yt-dlp 支持的网站列表（BiliBili）](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md) (读取于 2026-11-12)
- [openai/whisper：语音识别模型](https://github.com/openai/whisper) (读取于 2026-11-12)
- [少数派：AI Summary 与 B 站的“AI 视频总结”按钮](https://sspai.com/post/92145) (读取于 2026-11-12)
- [BibiGPT issue 148：B 站获取字幕的接口改了](https://github.com/JimmyLv/BibiGPT-v1/issues/148) (读取于 2026-11-12)
- [bilibili-API-collect：2026 年 1 月关停](https://github.com/SocialSisterYi/bilibili-API-collect) (读取于 2026-11-12)
- [Nemo2011/bilibili-api：停止维护，附 B 站委托律所的告知函](https://github.com/Nemo2011/bilibili-api) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/JimmyLv/BibiGPT-v1/issues/148
- https://github.com/steipete/summarize/issues/533
- https://www.v2ex.com/t/1001105

更新于 2026-11-27
