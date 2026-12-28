网页版：https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/

# 怎么批量获取小红书笔记数据？

> 看手上有什么：有关键词就逐页搜，有博主就翻主页列表，有一批链接就逐条取详情。12 月 28 日实跑，搜「护手霜 推荐」两页拿到 40 篇，没有重复；搜索结果的正文只有开头 60 字左右，全文和话题标签要取详情。附代码和每 1,000 篇的费用。

**简短回答：**用 okdata 社媒数据 API 的小红书接口，按手上有什么来选：有关键词，用笔记搜索逐页翻，每页约 20 篇，$0.045 一次；有博主，用博主笔记列表顺着游标翻完主页，每页约 20 篇，$0.035 一次；已经有一批笔记链接，就逐条取详情，$0.045 一篇。不用登录小红书账号，回来的是 JSON，写进表格或数据库都行。按关键词搜 1,000 篇大约 $2.25。

用下载器或浏览器脚本批量存小红书笔记，常见的情况是跑到一半开始报错。一个开源下载器的 [issue](https://github.com/JoeanAmier/XHS-Downloader/issues/508) 里，用户说单条、小批都正常，连续处理到 60 篇左右就开始「获取数据失败」；底下有人说，想把一个账号的图文和视频全存下来，没多久浏览器就被强制退出了登录。不登录也不行，另一个做市场雷达的项目[用游客身份抽查了两篇笔记详情](https://github.com/donghyq/market-radar/issues/5)，两篇都跳到了登录页。

改用接口，你自己的账号就不参与了。怎么批量拿，取决于你手上是关键词、博主，还是一批链接。

## 三种拿法，看手上有什么

| 手上有什么 | 用哪个接口 | 每次回来多少 | 每次多少钱 | 常见用途 |
|---|---|---|---|---|
| 关键词 | [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 约 20 篇 | $0.045 | 选题调研、品类声量、找爆文 |
| 博主主页链接或用户 ID | [小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/) | 约 20 篇，从新到旧 | $0.035 | 拆解对标号、盯竞品更新 |
| 一批笔记链接 | [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/) | 1 篇，带全文和话题标签 | $0.045 | 名单已经有了，补全文和最新互动数 |
| 要看某篇笔记的评论 | [小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) | 约 10 条 | $0.06 | 看用户怎么评价 |

搜索和博主列表都按游标翻页：把 `page.next_cursor` 作为 `cursor` 传回去，`page.has_more` 变成 false 就到底了。搜索可以加 `sort`（`general` 综合、`latest` 最新、`popular` 最热）、`type`（`image` 图文、`video` 视频）和 `time`（`day`、`week`、`half_year`）。只有分享短链、没有用户 ID 时，先用 `url=` 调一次[博主信息](/zh/apis/xiaohongshu/users/get/)换出 ID。

## 实跑：搜「护手霜 推荐」两页，再顺着作者往下查

12 月 28 日 11:27（北京时间），用综合排序搜「护手霜 推荐」，翻了两页。每页 20 篇，两页之间没有一篇重复，第二页之后还有下一页。

- 40 篇里 30 篇图文、10 篇视频。点赞中位数六百出头，1 万赞以上的 6 篇，不到 100 赞的 9 篇。
- 综合排序不按新旧排。40 篇里最近 30 天发的只有 11 篇，19 篇是三个月以前的，最早一篇发于 2025 年 2 月。要看最近的，加 `sort=latest` 或 `time=week`。
- 赞最多的是一条视频笔记，5.5 万赞、2 万收藏，发于 2026 年 1 月 9 日。搜索结果里它的正文只有开头 59 个字，没有话题标签；拿它的链接取一次详情，正文是完整的 470 字，带 14 个话题标签。40 篇搜索结果里，带话题标签的只有 12 篇。
- 再用这篇笔记的作者 ID 拉博主笔记列表。第一页 20 篇都是 12 月 9 日到 26 日发的，16 篇是视频，点赞中位数是 1，最多的一篇 37 个赞，还有 6 篇一个赞都没有。5.5 万赞那条在这个号上是孤例。照着搜索结果挑博主合作之前，先拉一页这个号最近的笔记看看。

这次 2 次搜索、1 次详情、1 次博主列表，一共 $0.17。

## 搜索结果和详情差在哪

| | 笔记搜索 | 笔记详情 |
|---|---|---|
| 标题、类型、发布时间、图片 | 有 | 有 |
| 正文 | 开头 60 字左右 | 全文（这次 470 字） |
| 话题标签 | 40 篇里 12 篇有 | 有（这次 14 个） |
| 点赞、收藏、评论、分享 | 有 | 有，是取的那一刻的数 |
| 浏览量 | 没有，小红书不公开 | 没有 |
| 作者粉丝数 | 没有 | 没有，要查[博主信息](/zh/apis/xiaohongshu/users/get/) |

拿不到的字段都写在回包的 `meta.unavailable` 里。浏览量标的是 `platform`，平台本身不公开；粉丝数标的是 `capability`，这几个接口不带，要另查。

所以批量拿的顺序是：先用搜索或博主列表把范围圈出来，一次 20 篇，便宜；按点赞、发布时间筛掉不要的，再给留下来的笔记取详情。

## 1,000 篇要花多少

| 要做的事 | 调用次数 | 费用 |
|---|---|---|
| 按关键词搜 1,000 篇 | 约 50 页 | $2.25 |
| 其中点赞最高的 100 篇再取详情 | 100 次 | $4.50 |
| 1,000 篇全部取详情 | 1,000 次 | $45.00 |
| 翻完一个有 300 篇笔记的博主主页 | 15 页 | $0.525 |

一个关键词能往下翻多少页，由小红书决定，所有工具都一样（见[小红书一个关键词为什么只能搜到两百来篇笔记](/zh/answers/xiaohongshu-search-result-limit/)）。要凑够 1,000 篇，就换着近义词和长尾词搜，比如「护手霜 推荐」「护手霜 平价」「护手霜 学生党」，每个词再换一两种排序，最后按笔记 ID 去重。

## 代码：几个关键词一起搜，去重，挑出来的再取详情

```python
import csv
import os

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
KEYWORDS = ["护手霜 推荐", "护手霜 平价"]  # 换成你的词
PAGES = 3  # 每个词翻几页，每页约 20 篇
DETAIL_TOP = 20  # 点赞最高的多少篇再取详情


def get(path, **params):
    resp = requests.get(API + path, headers=HEADERS, params=params, timeout=90)
    resp.raise_for_status()
    return resp.json()


notes = {}  # 笔记 ID -> 第一次搜到它的结果
for kw in KEYWORDS:
    cursor = None
    for _ in range(PAGES):
        params = {"query": kw, "sort": "general"}
        if cursor:
            params["cursor"] = cursor
        body = get("/v1/xiaohongshu/search/notes", **params)
        for n in body["data"]["items"]:
            notes.setdefault(n["id"], {**n, "keyword": kw})
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

likes = lambda n: n["metrics"].get("likes") or 0
top = sorted(notes.values(), key=likes, reverse=True)[:DETAIL_TOP]
details = {n["id"]: get("/v1/xiaohongshu/get/note", url=n["url"])["data"]["item"] for n in top}

with open("xhs_notes.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["关键词", "标题", "类型", "发布时间", "点赞", "收藏", "评论", "分享", "话题", "正文", "链接"])
    for n in notes.values():
        full = details.get(n["id"], n)  # 取过详情的用全文，没取的用搜索结果里的开头
        m = full["metrics"]
        w.writerow([n["keyword"], full.get("title") or "", full["type"], full["published_at"][:10],
                    m.get("likes"), m.get("favorites"), m.get("comments"), m.get("shares"),
                    " ".join(full.get("hashtags") or []), full.get("text") or "", full["url"]])
print(len(notes), "篇，已写入 xhs_notes.csv")
```

文件用 `utf-8-sig` 编码，Excel 直接双击打开不会乱码。`published_at` 是 UTC 时间，按北京时间算日期要加 8 小时。

## 常见问题

**要登录小红书账号吗？会不会被封号？** 不用登录。读的是公开笔记，你自己的账号不参与，也就谈不上封号。自己写爬虫要担心什么，见[爬小红书数据会被封号吗](/zh/answers/xiaohongshu-scraping-account-ban-risk/)。

**能拿到笔记的浏览量吗？** 拿不到，小红书不公开浏览量，回包里会写 `metrics.views: platform`。比热度就看点赞、收藏和评论。

**评论也要批量拿？** 用[小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)，每页约 10 条，翻页方式一样。整篇导出的写法见[怎么把一篇小红书笔记的全部评论导出到 Excel](/zh/answers/xiaohongshu-export-note-comments/)。

**要整理成 .xlsx？** 见[怎么把小红书搜索结果导出到 Excel](/zh/answers/xiaohongshu-search-export-excel/)。要导出某个博主的全部笔记，见[怎么导出一个小红书博主主页的全部笔记](/zh/answers/xiaohongshu-export-creator-notes/)。

**只想每天拿新发的笔记？** 用 `sort=latest`，和昨天存下的笔记 ID 比，没见过的就是新的。见[怎么监控小红书关键词，每天拿到新发布的笔记](/zh/answers/xiaohongshu-keyword-monitoring-new-notes/)。

**小红书开放平台能拿吗？** 拿不到笔记。开放平台服务的是店铺和给店铺做软件的服务商，见[小红书开放平台有哪些接口](/zh/answers/xiaohongshu-open-platform-api/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [小红书用户 ID 和小红书号有什么区别，接口要哪个？](https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

- [GitHub：JoeanAmier/XHS-Downloader issue #508「批次限制」](https://github.com/JoeanAmier/XHS-Downloader/issues/508) (读取于 2026-12-28)
- [GitHub：donghyq/market-radar issue #5「记录各采集渠道的登录障碍与评论获取范围」](https://github.com/donghyq/market-radar/issues/5) (读取于 2026-12-28)

这个问题出现过的地方（读取于 2026-12-28）：

- https://github.com/JoeanAmier/XHS-Downloader/issues/508
- https://github.com/donghyq/market-radar/issues/5

更新于 2026-12-28
