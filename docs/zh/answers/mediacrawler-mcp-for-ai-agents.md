网页版：https://okdata.online/zh/answers/mediacrawler-mcp-for-ai-agents/

# MediaCrawler 有 MCP 或 API 版吗？想直接给 AI 智能体用

> MediaCrawler 在本地用你的账号采集抖音、小红书、B站、微博。如果智能体要在对话中途按需取数，这里是托管 MCP 和 API 的做法和费用。

**简短回答：**MediaCrawler 是本地爬虫，要用你的账号登录、把结果写进文件，智能体没法在对话中途直接问它要数据。这类场景更适合托管接口：okdata 通过 MCP 和 HTTP 提供抖音、小红书、B站、微博的搜索和评论，不需要登录。抖音搜一次 $0.022，B站评论每页 $0.0025。

有人在 MediaCrawler 的 issue 里问要不要做 MCP 版，原因很简单：它的工作方式和智能体对不上。MediaCrawler 是先配好关键词，启动采集，在浏览器里扫码，等它跑完，再去读它写出的 CSV 或数据库。智能体正好反过来：聊到一半，它判断需要 20 条讲空气炸锅的抖音视频和前三条下面的评论，而且最好几秒钟就拿到。okdata 就是为后一种用法做的。每个问题是一次 HTTP 调用或一次 MCP `call`，返回 JSON，任何地方都不用登录你的账号。

## 能对应上的部分

| MediaCrawler 平台 | 对应的托管接口 |
|---|---|
| 抖音 | [视频搜索](/zh/apis/douyin/videos/search/)、[视频详情](/zh/apis/douyin/videos/get/)、[评论](/zh/apis/douyin/videos/comments/list/)、[账号信息](/zh/apis/douyin/users/get/)、作品列表、热搜 |
| 小红书 | [笔记搜索](/zh/apis/xiaohongshu/notes/search/)、笔记详情、[评论](/zh/apis/xiaohongshu/notes/comments/list/)、博主信息、博主笔记、热点话题 |
| B站 | 视频搜索、视频详情、[评论](/zh/apis/bilibili/videos/comments/list/)、热门榜 |
| 微博 | [微博搜索](/zh/apis/weibo/posts/search/)、账号信息、热搜 |
| 快手、贴吧、知乎 | 暂不支持 |

## 一个典型任务的花费

假设让智能体看看抖音和小红书用户怎么聊某个产品，两边各读点赞最高的 5 条内容下的评论：

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 抖音搜索 2 页 | 2 | $0.044 |
| 小红书搜索 2 页 | 2 | $0.09 |
| 抖音评论，5 条视频各 2 页 | 10 | $0.025 |
| 小红书评论，5 篇笔记各 2 页 | 10 | $0.45 |
| 合计 | 24 | $0.609 |

## 怎么接

MCP 客户端只要填地址 `https://api.okdata.online/mcp`，再加一个 `Authorization: Bearer` 请求头；各客户端的写法见 [MCP 页](/zh/mcp/)。如果你的智能体就是一段脚本，同样的数据一个 GET 就能拿到：

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

videos = get("/v1/douyin/search/videos", query="空气炸锅", sort="most_liked",
             fields="id,title,metrics.likes,metrics.comments")["items"]
top = videos[0]
comments = get("/v1/douyin/list/video_comments", id=top["id"], sort="hot",
               fields="text,likes,ip_location")["items"]
print(top["title"], len(comments), "条评论")
```

## 用起来会注意到的差别

- 评论接口返回一级评论和回复数，MediaCrawler 还能采二级回复（楼中楼）。
- 每一页都是一次付费调用。MediaCrawler 按页不花钱，花的是你的时间、你的账号，以及账号被风控的风险。
- 只有公开数据，需要登录才能看的内容拿不到。
- 平台不显示的字段返回 null，并在 `meta.unavailable` 里列出，智能体能分清是缺数据还是真为零。

## 什么时候 MediaCrawler 更合适

一次性采 10 万条评论，要采快手、贴吧或知乎，或者需要二级回复，这些情况下 MediaCrawler 免费又全面，原始字段也都在你手里。不少团队两个一起用：偶尔的大批量数据集交给 MediaCrawler，智能体每天要问的那些零散问题交给接口。评论分析的完整做法见[口碑与评论分析方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [海外团队要抖音、微博、B 站三家的数据，有英文接口吗？](https://okdata.online/zh/answers/chinese-social-media-api-english/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/D-ing-Y/Campus-Recruitment-Agent/issues/1

更新于 2026-11-12
