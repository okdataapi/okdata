网页版：https://okdata.online/zh/answers/douyin-export-comments-sentiment/

# 怎么导出抖音视频评论做情感分析？

> 用 API 拉取抖音视频下的全部一级评论，把内容、点赞、回复数、时间和 IP 属地存成 CSV，并为情感分析做好准备。每 1,000 条的成本。

**简短回答：**用每条视频的 ID 调 okdata 的抖音视频评论接口，顺着游标往下翻；每页约 20 条，$0.0025 一次，所以 1,000 条评论需要 50 次调用，共 $0.125。每条评论带内容、点赞、回复数、时间和 IP 属地，可以直接喂给情感模型。

产品团队刚上了一款新手机壳，想知道抖音用户怎么看：夸什么，嘲什么，哪些地区更在意。原材料是相关的 30 条最火视频下的评论区，几千条评论。爬虫常常只抓到视频标题文案，或者翻到一半提示 account blocked。走 API 的话，分三步。

## 1. 选视频

用[抖音视频搜索](/zh/apis/douyin/videos/search/)，`sort=most_liked`；或者用[视频详情](/zh/apis/douyin/videos/get/)把已有的分享链接转成 ID。每条视频的 `metrics.comments` 能告诉你评论区有多大。

## 2. 拉评论

[抖音视频评论](/zh/apis/douyin/videos/comments/list/)传入视频 `id`，可选 `sort`（`hot` 或 `latest`）。每条评论有 `text` 内容、`published_at` 时间、`likes` 点赞、`replies`（楼下回复数）、`ip_location`（抖音展示的省份）和评论者信息。

## 3. 打分

先清洗文本，再用情感模型或者给大模型一套固定标签去分类，并按点赞数给每条评论加权：一条有 2,000 个赞的吐槽，代表的人比一条零赞的多得多。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 找 40 条视频 | 搜索 2 页 | $0.044 |
| 30 条视频 × 5 页评论 | 150 | $0.375 |
| 任意视频的 1,000 条评论 | 50 | $0.125 |

## 脚本

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/douyin/list/video_comments"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

with open("douyin_comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["video_id", "published_at", "text", "likes", "replies", "ip_location"])
    for vid in ["7301234567890123456"]:
        params = {"id": vid, "sort": "hot"}
        for _ in range(5):
            body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
            for c in body["data"]["items"]:
                w.writerow([vid, c["published_at"], c["text"], c["likes"], c["replies"], c["ip_location"]])
            if not body["page"]["has_more"]:
                break
            params["cursor"] = body["page"]["next_cursor"]
```

## 打分之前

- 抖音的表情在文本里是 `[捂脸]`、`[赞]` 这样的代码。要么映射成情绪提示，要么去掉，很多模型会读错。
- 只有一级评论。视频上的评论数把回复也算进去了，所以导出的行数会比显示的少；`replies` 能告诉你哪几条下面吵得最凶。
- “哈哈哈”“求链接”这种短评论很多。事先想好，表达购买意向的评论算不算正面。
- IP 属地是抖音展示的省份，不是精确位置。

## 其他选择

只有一条视频的话，手动往下刷、复制就行。MediaCrawler 这类工具可以用登录账号把评论和回复一起抓下来。舆情系统能直接给出情感分，但每月费用高得多。连同小红书、微博在内的完整报告做法，见[口碑分析方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [腾讯元宝能读抖音、小红书的数据吗？](https://okdata.online/zh/answers/yuanbao-douyin-xiaohongshu-data/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [怎么监控抖音上的品牌提及，每天拿到新发布的视频？](https://okdata.online/zh/answers/douyin-keyword-monitoring/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cv-cat/DouYin_Spider/issues/14

更新于 2026-11-12
