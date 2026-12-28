网页版：https://okdata.online/zh/answers/douyin-xiaohongshu-video-to-text/

# 抖音、小红书视频怎么批量转文字？口播文案提取实测（2026）

> 按视频 ID 把抖音、小红书视频里说的话转成全文和带时间的分段，不用下载视频、不用登录。实测 5 条视频的耗时、错字和费用，以及怎么交给 AI 做总结。

**简短回答：**用okdata的视频转文字接口，传视频 ID，返回口播全文和带开始、结束秒数的分段：[抖音](/zh/apis/douyin/videos/transcript/get/)每条 $0.06，[小红书](/zh/apis/xiaohongshu/videos/transcript/get/)每条 $0.095，视频最长 30 分钟。先用搜索拿到视频 ID，一个关键词转 5 条抖音视频约 $0.322。

做选题、拆对标账号、给商品写详情页，最想要的往往是视频里那几句话。一条条点开听写太慢，而抖音和小红书的视频大多没有能直接拿的字幕。

okdata 的视频转文字接口按视频 ID 返回口播内容：一段全文 `text`，加上一组 `segments`，每段带开始和结束的秒数。不用下载视频，不用登录抖音或小红书账号，海外服务器也能调。

## 两个接口

| 平台 | 接口 | 价格 | 限制 |
|---|---|---|---|
| 抖音 | [抖音视频转文字](/zh/apis/douyin/videos/transcript/get/) | 每条 $0.06 | 视频最长 30 分钟 |
| 小红书 | [小红书视频转文字](/zh/apis/xiaohongshu/videos/transcript/get/) | 每条 $0.095 | 视频笔记，最长 30 分钟 |

返回格式和 [B站视频字幕](/zh/apis/bilibili/videos/transcript/get/)、[TikTok 字幕](/zh/apis/tiktok/videos/transcript/get/)一样，同一段代码能处理几个平台。同一条视频转过一次会存下来，再查返回更快，照常按次计费。超过 30 分钟的视频会返回 `invalid_params`。

## 实测：5 条“羽绒服怎么选”

2026 年 11 月 27 日，我们在抖音搜“羽绒服怎么选”，拿第一页前 5 条视频去转文字；又在小红书搜同一个词，转了一条视频笔记。

| 视频 | 时长 | 等待 | 字数 | 结果 |
|---|---|---|---|---|
| 抖音，1.2 万赞 | 1 分 34 秒 | 23 秒 | 460 | 成功 |
| 抖音，1110 赞 | 34 秒 | 9 秒 | 224 | 成功 |
| 抖音，2.5 万赞 | 2 分 4 秒 | 39 秒 | 634 | 成功 |
| 抖音，6.6 万赞 | 1 分 49 秒 | 18 秒 | 652 | 成功 |
| 抖音，4548 赞 | — | 15 秒 | — | 这次没取到结果，没扣费 |
| 小红书视频笔记 | 2 分 26 秒 | 16 秒 | — | 成功，17 段 |

两次搜索加 5 次成功的转写，当天一共花了 $0.315；按现在的价格是 $0.402。

转出来的内容能直接比较。4 条抖音视频不约而同教了三件事：看水洗标上的执行标准、看绒子含量、别信商家的文字游戏。但它们说的标准年份对不上：一条说 2021 年之后的是新标，另一条说最新的是 2024 版。几条视频放在一起读，这种矛盾一眼就能看到，写进自己的内容之前要先核实。小红书那条讲的是儿童三防羽绒服的含氟整理剂，和抖音的角度完全不同。

## 三个要注意的地方

**同音错字。** 转文字是语音识别，“绒子含量”被写成了“溶子含量”，“水洗标”写成了“熟洗标”，英文缩写会被拆开。交给模型时说一句“这是语音识别稿，可能有同音错字”，它一般能自己纠正；要发布的文字还是要人看一遍。

**只有声音。** 画面上的字、商品和镜头都不在结果里。很多带货视频把价格和卖点写在画面上，这部分拿不到。纯音乐、没有人说话的视频，转出来几乎是空的。

**偶尔取不到。** 5 条里有 1 条这次没取到结果，返回 `fetch_failed`，这次没有扣费，过一会儿重试即可。批量跑的时候遇到失败就跳过，别让一条停掉整批。

## 代码

```python
import os, requests

API, H = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    return requests.get(API + path, headers=H, params=params, timeout=330).json()

found = call("/v1/douyin/search/videos", query="羽绒服怎么选")
for v in found["data"]["items"][:5]:
    r = call("/v1/douyin/get/video_transcript", id=v["id"])
    if r["code"] != "ok":
        print(v["id"], "跳过：", r["code"])
        continue
    segs = r["data"]["item"]["segments"]
    lines = [f"[{int(s['start'])//60:02d}:{int(s['start'])%60:02d}] {s['text']}" for s in segs]
    open(f"{v['id']}.txt", "w").write(v["text"] + "\n\n" + "\n".join(lines))
```

小红书把路径换成 `/v1/xiaohongshu/get/video_transcript`，ID 用视频笔记的 ID（先用[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)找到）。

转写一条一般要等十几到几十秒，慢的时候接近 5 分钟，`timeout` 设 330 秒，别比这个短；视频多的话开几个线程并发。

## 交给 AI

把每条的文字稿连同标题和点赞数一起给模型：

```text
下面是同一个关键词下 5 条抖音视频的口播稿（语音识别，可能有错字）。
1. 每条用一句话概括讲了什么；
2. 列出几条视频都提到的要点，和它们说法矛盾的地方；
3. 点赞最高的那条，开头 10 秒是怎么抓人的；
4. 如果我要做一条同题视频，给我一个不重复的角度。
```

在 Claude、Cursor 等支持 MCP 的工具里接上 [okdata 的 MCP 服务](/zh/mcp/)，可以直接说“把抖音上‘羽绒服怎么选’最热的 5 条视频转成文字，总结它们共同的说法”，模型会自己搜索、转写、汇总，并告诉你花了多少钱。

## 花多少钱

一个关键词搜一页、转 5 条抖音视频：$0.322。每周盯 4 个关键词、每个转 5 条，一个月约 $5.152。小红书同样的量，一个月约 $8.32。

新注册的账户一般自带 $0.20 试用额度，够转两三条视频试试效果。

## 直接用开源命令行

我们开源了 [video-to-text](https://github.com/okdataapi/video-to-text)：把 App 里复制的分享文案整段贴进去，自动认出平台和链接，输出纯文本、SRT / VTT 字幕、带时间点的 Markdown 或 JSON，一次可以给多个链接。

不想装命令行，也可以直接在[控制台的视频转文字](https://okdata.online/zh/console/transcribe/)里贴链接，网页上就能看到文字稿，并下载 TXT、SRT 或 Markdown。

## 用到的接口

- [抖音视频转文字](https://okdata.online/zh/apis/douyin/videos/transcript/get/) `douyin.videos.transcript.get`：$0.06/次
- [小红书视频转文字](https://okdata.online/zh/apis/xiaohongshu/videos/transcript/get/) `xiaohongshu.videos.transcript.get`：$0.095/次
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-27）：

- https://okdata.online/zh/apis/douyin/videos/transcript/get/

更新于 2026-11-29
