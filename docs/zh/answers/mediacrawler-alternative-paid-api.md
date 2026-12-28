网页版：https://okdata.online/zh/answers/mediacrawler-alternative-paid-api/

# MediaCrawler 老是跑不通，换付费接口值不值？

> MediaCrawler 扫码登录失效、小红书评论拉不下来时，同样的小红书、抖音任务换成按次付费接口要花多少钱，以及什么情况下继续用 MediaCrawler。

**简短回答：**当你的时间比数据费贵时，就值。大家拿 MediaCrawler 跑的那些任务，在 okdata 上不用登录：小红书搜索 1000 篇 $2.25，小红书评论 1000 条 $6.00，抖音评论 1000 条 $0.125。需要目录里没有的平台，或者你乐意自己维护，就继续用 MediaCrawler。

MediaCrawler 是个好项目，它的 issue 区也老老实实记录了浏览器式采集的代价：小红书扫码登录突然失效，登录后十几秒评论采集就报 RetryError，账号收到风控提醒。每遇到一次，就搭进去一个下午。要算的就是：按次付费，比这些下午便宜吗？

## 同样的任务，标上价格

MediaCrawler 的几种主要模式，对应到接口是这样：

| MediaCrawler 模式 | 接口 | 价格 | 每 1000 条 |
|---|---|---|---|
| 小红书关键词搜索 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | $0.045 / 20 篇 | $2.25 |
| 小红书评论 | [小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) | $0.06 / 10 条 | $6.00 |
| 抖音关键词搜索 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | $0.022 / 7 条 | $3.146 |
| 抖音评论 | [抖音视频评论](/zh/apis/douyin/videos/comments/list/) | $0.0025 / 20 条 | $0.125 |
| 创作者模式 | [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)、[抖音账号作品列表](/zh/apis/douyin/users/videos/list/) | 按页 | 见接口页 |

一次典型的运行：5 个关键词，每个翻 10 页小红书搜索，再给 50 篇笔记各拉 3 页评论，合计 $11.25。

## 不开浏览器的同一条流程

```python
import json, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

notes = get("/v1/xiaohongshu/search/notes", query="露营 装备", sort="popular")["data"]["items"]
with open("xhs_comments.jsonl", "w", encoding="utf-8") as out:
    for note in notes[:10]:
        for c in get("/v1/xiaohongshu/list/note_comments", id=note["id"])["data"]["items"]:
            out.write(json.dumps({"note_id": note["id"], **c}, ensure_ascii=False) + "\n")
```

不扫码、不用 Cookie、不装 Playwright。

## 换之前要知道的差别

- MediaCrawler 能抓二级评论；这里的接口返回一级评论，附带回复数。
- MediaCrawler 还支持快手、贴吧、知乎，这些不在本目录里。
- 只有登录后才能看到的内容不在范围内，okdata 只提供公开数据。

## 什么时候继续用 MediaCrawler

需要上面那几个额外平台；量大到按次付费的总额超过你维护的时间成本；或者本来就是想学爬虫怎么写。这几种情况都可以留着它。除此之外，[内容研究](/zh/solutions/content-research/)里有一套完整的小红书接口做法。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)
- [怎么用大模型从抖音、小红书评论里提炼用户痛点？](https://okdata.online/zh/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/linwenqiang/ai-workbench-3/issues/13
- https://github.com/D-ing-Y/Campus-Recruitment-Agent/issues/1

更新于 2026-11-12
