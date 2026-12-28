网页版：https://okdata.online/zh/answers/can-ai-watch-douyin-video/

# ChatGPT 或 Claude 能看抖音视频吗？（2026）

> 把抖音链接贴给 AI，它拿不到视频画面。先把口播转成文字，再加上文案、数据和评论，模型就能总结；每一步花多少钱。

**简短回答：**靠一条链接不行：模型拿到的是一个播不了的页面。但视频里说的话可以先转成文字再给它：okdata 的[抖音视频转文字](/zh/apis/douyin/videos/transcript/get/)按视频 ID 返回口播全文和带时间的分段，每条 $0.06（30 分钟以内）。文案、话题、作者和数据用视频详情取，每次 $0.0025；评论每页 $0.0025。

很多人把抖音链接贴进对话框，让 AI 总结一下。得到的往往是拒绝，更糟的是一段说得头头是道、其实是根据链接文字猜出来的总结。模型根本没看到视频。抖音网页是一个靠脚本加载播放器的空壳，抓取页面的工具通常只能拿到这个壳。从接口层面看，Anthropic 和 OpenAI 的视觉文档列出的视觉输入都是图片格式（JPEG、PNG、WebP、GIF），Claude 的文档还说明动图只取第一帧。聊天 App 能不能上传视频文件，取决于具体产品和套餐，而且经常变，请看它们自己的帮助页面；不管怎样，抖音链接都不是文件。

## 模型能读到抖音视频的哪些信息

| 内容 | 来源 | 字段 |
|---|---|---|
| 文案和话题 | [视频详情](/zh/apis/douyin/videos/get/) | `text`、`hashtags` |
| 作者 | 视频详情 | `author.name`、`author.id` |
| 点赞、评论、分享、收藏 | 视频详情 | `metrics.*`（播放量不公开） |
| 发布时间、时长、背景音乐 | 视频详情 | `published_at`，加 `view=full` 时的 `ext.duration_ms` 和 `ext.music` |
| 观众怎么说 | [视频评论](/zh/apis/douyin/videos/comments/list/) | `text`、`likes`、`ip_location`，按最热排 |
| 图文作品的图片 | 视频详情 | `images`，视觉模型可以直接看 |
| 口播内容 | [视频转文字](/zh/apis/douyin/videos/transcript/get/) | `text` 全文，`segments` 带开始和结束秒数 |

“帮我看看这条视频”背后真正的问题，通常是：讲的是什么，效果怎么样，大家怎么看。这些信息往往已经够了。抖音文案普遍很短，所以评论承担了很大一部分答案。

还缺的是画面：画面上的字、商品和镜头都读不到。okdata 不返回抖音视频文件，转文字接口只转视频里说的话。

## 通过 MCP 来做

把 okdata 的 MCP 服务器（https://api.okdata.online/mcp）接到 Claude、ChatGPT 或其他 MCP 客户端，然后直接说：“查一下这条抖音视频和它的热门评论，告诉我观众喜欢什么、吐槽什么。”模型会自己调用视频详情和评论接口。

| 请求 | 调用次数 | 费用 |
|---|---|---|
| 只查视频详情 | 1 | $0.0025 |
| 详情加两页评论 | 3 | $0.0075 |
| 20 条视频，同样深度 | 60 | $0.15 |

## 示例：自己拼好上下文

```python
import os, requests

API, H = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
link = "https://v.douyin.com/iRk7pQe/"

v = requests.get(API + "/v1/douyin/get/video", headers=H, timeout=60,
                 params={"url": link, "view": "full"}).json()["data"]["item"]
c = requests.get(API + "/v1/douyin/list/video_comments", headers=H, timeout=60,
                 params={"id": v["id"], "fields": "text,likes"}).json()["data"]["items"]

context = (f"文案：{v['text']}\n话题：{v['hashtags']}\n作者：{v['author']['name']}\n"
           f"点赞 {v['metrics']['likes']}，评论 {v['metrics']['comments']}，收藏 {v['metrics']['favorites']}\n"
           "热门评论：\n" + "\n".join(f"- ({x['likes']}) {x['text']}" for x in c))
print(context)   # 贴给任意模型，或者放进你自己的 API 请求里
```

## 需要口播内容时

调[抖音视频转文字](/zh/apis/douyin/videos/transcript/get/)，传视频 ID，每条 $0.06，视频最长 30 分钟。同一条视频转过一次会存下来，再查返回更快，照常按次计费。2026 年 11 月 27 日我们转了 4 条“羽绒服怎么选”的热门视频（34 秒到 2 分钟），每条等了 9 到 39 秒；另有 1 条这次没取到结果，没有扣费。慢的时候一条会接近 5 分钟，自己调的话请求的 `timeout` 设 330 秒。转出来的文字有同音错字，比如把“绒子含量”写成“溶子含量”，交给模型时说明一句是语音识别稿就行。做法和实测见[抖音、小红书视频怎么转文字](/zh/answers/douyin-xiaohongshu-video-to-text/)。

- 达人和代理公司手里通常也有脚本，直接问更准。
- YouTube 可以直接拿字幕，见[让 Claude 总结 YouTube 视频](/zh/answers/summarize-youtube-video-claude/)。

把抖音数据接进这两个助手的做法，见[通过 MCP 让 Claude 读抖音数据](/zh/answers/claude-douyin-data-mcp/)和[给 ChatGPT 接上抖音数据](/zh/answers/chatgpt-douyin-xiaohongshu-data/)。

## 用到的接口

- [抖音视频转文字](https://okdata.online/zh/apis/douyin/videos/transcript/get/) `douyin.videos.transcript.get`：$0.06/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音视频转文字为什么是空的，或者转出一串乱码？](https://okdata.online/zh/answers/douyin-transcript-empty-or-garbled/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)
- [怎么写一个能抓抖音评论、小红书笔记的 Claude Code Skill？](https://okdata.online/zh/answers/agent-skill-social-media-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

- [Claude vision docs: supported formats are JPEG, PNG, GIF and WebP images; animations use the first frame](https://platform.claude.com/docs/en/build-with-claude/vision) (读取于 2026-11-12)
- [OpenAI images and vision guide: image input file types](https://developers.openai.com/api/docs/guides/images-vision) (读取于 2026-11-12)
- [Whisper: open-source speech recognition](https://github.com/openai/whisper) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://community.openai.com/t/allow-chatgpt-to-watch-authorized-videos-for-storytelling-video-analysis/1388052
- https://github.com/ruanyf/weekly/issues/9229

更新于 2026-11-27
