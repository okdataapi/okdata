网页版：https://okdata.online/zh/answers/douyin-transcript-empty-or-garbled/

# 抖音视频转文字为什么是空的，或者转出一串乱码？

> 很多抖音视频根本没人说话，只有音乐或画面，转文字就会是空的或几个不相干的词。附 10 条热门视频的实跑结果、怎么识别和花费。

**简短回答：**多半是视频里没人说话。语音识别遇到纯画面会返回空，遇到纯音乐会转出歌词，遇到背景噪音有时会冒出几个别的语言的词。我们用 okdata 把抖音高完播榜播放最高的 10 条视频转成文字：1 条已删除，剩下 9 条里 3 条没人声、2 条只有歌、只有 4 条有人说话。10 条一共 $0.60。

把抖音视频链接拿去转文字，结果返回空字符串，或者一段歌词，甚至一句法语。这通常不是接口坏了，而是很多抖音视频本来就没人说话。

## 10 条热门视频的实际情况

2026 年 12 月 8 日，我们把 12 月 5 日抖音高完播榜上播放最高的 10 条视频，用开源的 [video-to-text](https://github.com/okdataapi/video-to-text) 转成文字，10 条一共 $0.60：

| 结果 | 条数 | 转出来的内容 |
|---|---|---|
| 有人说话 | 4 | 36 到 120 个汉字 |
| 只有音乐 | 2 | 歌词 |
| 没人声 | 3 | 空，或几个不相干的词 |
| 已删除 | 1 | `not_found` |

有人说话的 4 条里，有 2 条是两个账号发的同一段新闻，转出来的文字几乎一字不差。

「不相干的词」值得留意：一条 12 秒、没人说话的宠物视频，转出来是一句法语。语音识别会努力在噪音里「听」出词来，所以转出来很短、语言又对不上的，基本可以判定是没人声。

## 怎么处理

- **看长度**：平均每秒不到几个字的，当成「无人声」，别当正文用；
- **看语言**：中文视频转出别的语言，就是噪音；
- **用文案和话题补**：纯音乐、纯画面的视频，唯一的文字就是作者写的文案，用[抖音视频详情](/zh/apis/douyin/videos/get/)（$0.0025）拿；
- **视频会被删**：几天前榜单或搜索里的视频，可能已经没了；`not_found` 也算一次调用。

## 接口

| 要什么 | 接口 | 价格 |
|---|---|---|
| 抖音视频转文字 | [抖音视频转文字](/zh/apis/douyin/videos/transcript/get/) | $0.06 |

```bash
git clone https://github.com/okdataapi/video-to-text
cd video-to-text
export OKDATA_API_KEY=你的 key
python3 video_to_text.py -f links.txt --format json -o out --dry-run
```

`--dry-run` 先算钱，不调用。新 key 自带 $0.20 试用额度。

## 用到的接口

- [抖音视频转文字](https://okdata.online/zh/apis/douyin/videos/transcript/get/) `douyin.videos.transcript.get`：$0.06/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [ChatGPT 或 Claude 能看抖音视频吗？（2026）](https://okdata.online/zh/answers/can-ai-watch-douyin-video/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [抖音、小红书视频怎么批量转文字？口播文案提取实测（2026）](https://okdata.online/zh/answers/douyin-xiaohongshu-video-to-text/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-08）：

- https://github.com/okdataapi/video-to-text

更新于 2026-12-08
