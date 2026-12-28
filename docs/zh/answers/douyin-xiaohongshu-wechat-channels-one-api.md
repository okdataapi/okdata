网页版：https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/

# 抖音、小红书、视频号的数据有没有一个 API 能统一拿到？

> 一个 Key 搜抖音、小红书和视频号，返回同一种帖子结构。三个搜索各给什么、哪些数字是空的、每周花多少钱，附 Python 代码。

**简短回答：**有。okdata 用一个 Key 就能搜这三个平台，结果都是同一种帖子对象：抖音视频搜索 $0.022 一页，小红书笔记搜索 $0.045 一页，视频号视频搜索 $0.095 一页。视频号搜索结果里没有点赞、评论数，要的那几条再用视频号视频详情补，$0.022 一条。每周 5 个关键词三个平台各搜一遍，补 20 条视频号的数字，再拉每个平台前 10 条的评论，共 $2.905。

一个做咖啡的品牌，每周要一张表：抖音、小红书、视频号上这周大家发了哪些“冻干咖啡”的内容，点赞和评论放在一起比。三个平台的开放平台各自要单独申请、单独审核，而且主要服务登录并授权给你应用的账号（区别见[官方 API 和第三方数据接口](/zh/answers/official-api-vs-third-party-social-data/)）。常用的开源爬虫能抓抖音和小红书，视频号到 2026 年 11 月在其中一个项目里还是待实现的功能建议。用一个数据接口、一个 Key，三个平台都能拿。

## 三个搜索接口

| 平台 | 接口 | 每页 | 价格 |
|---|---|---|---|
| 抖音 | [抖音视频搜索](/zh/apis/douyin/videos/search/) | 约 7 条视频 | $0.022 |
| 小红书 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 约 20 篇笔记 | $0.045 |
| 视频号 | [视频号视频搜索](/zh/apis/wechat_channels/videos/search/) | 约 10 条视频 | $0.095 |

三个接口返回的都是[帖子对象](/zh/docs/objects/post/)：`id`、`url`、`text`、`published_at`（UTC 时间）、`author`，以及 `metrics` 里的 `likes`、`comments`、`shares`、`favorites`。平台不给的数字是 `null`，`meta.unavailable` 会写明是哪个字段、为什么没有。所以一个循环就能把三个平台写进同一组列。

## 一个关键词的实测

2026 年 11 月 23 日，我们用“冻干咖啡”在三个平台各搜了一次，第一页，默认排序：

| | 抖音 | 小红书 | 视频号 |
|---|---|---|---|
| 返回条数 | 7 | 20 | 10 |
| 这一页最高点赞 | 9363 | 23907 | 没给 |
| 点赞、评论、转发、收藏 | 有 | 有 | null |
| 播放量 | null | null | null |
| 作者粉丝数 | 有 | null | null |
| 发布时间范围 | 2025-07-29 到 2026-06-23 | 2021-04-26 到 2026-11-19 | 2026-04-01 到 2026-11-11 |

由此有三点。视频号搜索只给文字、作者、时间和封面，不给数字，要点赞、评论、转发、收藏，就拿搜索结果里 `export/…` 开头的 ID 调[视频号视频详情](/zh/apis/wechat_channels/videos/get/)。一页不一定满：抖音这次只回来 7 条，不是 20 条。默认排序会混进老内容，要“这一周”的就传 `sort=latest`（三个平台都支持），视频号还能用 `published_within=week`，或者自己按 `published_at` 过滤。抖音播放量要单独调[抖音视频播放量](/zh/apis/douyin/videos/metrics/)，$0.0025 一次。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SEARCH = {
    "douyin": "/v1/douyin/search/videos",
    "xiaohongshu": "/v1/xiaohongshu/search/notes",
    "wechat_channels": "/v1/wechat_channels/search/videos",
}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=90).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']}: {body['message']}")
    return body["data"]

rows = []
for platform, path in SEARCH.items():
    for post in call(path, query="冻干咖啡", sort="latest")["items"]:
        if platform == "wechat_channels":
            post = call("/v1/wechat_channels/get/video", id=post["id"])["item"]
        m = post["metrics"]
        rows.append([platform, post["published_at"], post["author"]["name"],
                     m.get("likes"), m.get("comments"), post["url"]])
```

不想写代码，就把 `https://api.okdata.online/mcp` 加成 MCP 服务器（步骤见 [MCP 页面](/zh/mcp/)），直接让 AI 出同一张表。

## 每周扫一遍，费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 5 个关键词，三个平台各翻 2 页 | 30 | $1.62 |
| 补 20 条视频号视频的数字 | 20 | $0.44 |
| 每个平台前 10 条内容的第一页评论 | 30 | $0.845 |
| 一周合计 | 80 | $2.905 |

价格以美元计，预付，支持银行卡、支付宝和微信支付，新注册的账户一般有免费试用（$0.20 额度）。

## 盯账号而不是关键词

要跟的是竞品账号而不是话题，就列每个账号最新的内容：[抖音账号视频列表](/zh/apis/douyin/users/videos/list/)（$0.0025 一页）、[小红书账号笔记列表](/zh/apis/xiaohongshu/users/notes/list/)（$0.035）和[视频号账号视频列表](/zh/apis/wechat_channels/users/videos/list/)（$0.045）。和视频号搜索不同，账号视频列表里带点赞、评论、转发和收藏。视频号账号用 `v2_…@finder` 形式的 ID，[怎么找这个 ID](/zh/answers/wechat-channels-finder-id/)。

## 相关

- 账号多了怎么算钱：[每天跟踪 50 个竞品账号要花多少](/zh/answers/competitor-accounts-tracking-cost/)
- 每天早上一份文字总结：[竞品发了什么的 AI 日报](/zh/answers/ai-competitor-daily-report/)
- 视频号搜索的细节：[视频号视频怎么按关键词搜，拿到点赞和评论数](/zh/answers/wechat-channels-video-search-likes-comments/)
- 对应场景：[竞品监控](/zh/solutions/competitor-monitoring/)

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`：$0.095/次 · 每页约 10 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) `wechat_channels.videos.get`：$0.022/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) `wechat_channels.users.videos.list`：$0.045/次 · 每页约 15 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [视频号 API Python 教程：搜索、作品、账号和评论（2026）](https://okdata.online/zh/guides/wechat-channels-api-python/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-23）：

- https://github.com/NanmiCoder/MediaCrawler/issues/1008

更新于 2026-11-23
