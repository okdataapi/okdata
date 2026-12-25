网页版：https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/

# 怎么导出一个小红书博主主页的全部笔记？

> 按从新到旧列出某个小红书博主的全部笔记，带点赞、收藏和评论数，存成表格。每个博主要花多少钱，以及需要注意的地方。

**简短回答：**把博主的用户 ID 传给 okdata 的小红书博主笔记列表接口，顺着游标往下翻；每页约 20 篇，$0.035 一次。有 300 篇笔记的博主需要 15 次调用，共 $0.525；翻到已经存过的笔记就可以提前停下。

想拆解一个竞品小红书账号：哪些笔记爆了，多久发一次，反复在讲哪些话题。这需要把主页上的每一篇笔记连同数据放进一张表。下载类工具能存图片，但给不了一张干净的表；爬虫又经常只抓到第一屏，或者抓到的篇数比主页显示的少。博主笔记列表接口会一页页把它们全列出来，再用一小段脚本整理成表。

## 调用步骤

1. 手上是分享短链而不是 ID 时，先用 `url=` 调一次[博主信息](/zh/apis/xiaohongshu/users/get/)，返回里有用户 `id`，`posts` 是笔记总数。`xiaohongshu.com/user/profile/<id>` 这种链接本身就包含 ID。
2. 用 `id` 调[小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)。每页约 20 篇，从新到旧，带标题、类型（图文或视频）、封面图、发布时间、点赞、收藏和评论数。
3. 把 `page.next_cursor` 作为 `cursor` 传回去，直到 `page.has_more` 为 false。

## 每个博主的费用

| 主页笔记数 | 调用次数 | 费用 |
|---|---|---|
| 60 | 3 | $0.105 |
| 300 | 15 | $0.525 |
| 1,000 | 50 | $1.75 |

每周更新时只取第一页，碰到已经存过的笔记 ID 就停，通常每个博主每周只花 $0.035。

## 脚本

```python
import os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/user_notes"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
params, rows = {"id": "5f1234567890abcdef123456"}, []

while True:
    body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
    rows += [(n["id"], n["title"], n["published_at"], n["metrics"]["likes"], n["metrics"]["favorites"]) for n in body["data"]["items"]]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]
print(len(rows), "notes")
```

## 注意事项

- 列表里每篇笔记不重复带作者昵称，因为作者就是你查询的这个账号；`meta.unavailable` 会列出这些字段。
- 小红书不公开浏览量，`metrics.views` 为 null。
- 要一篇笔记的完整正文和全部图片，[笔记详情](/zh/apis/xiaohongshu/notes/get/)（每篇 $0.045）是最完整的来源，只对真正要细读的笔记调用就好。
- 如果博主隐藏或限制了部分笔记，公开列表的篇数可能比主页上的计数略少。

## 其他做法

如果你要的是把几个博主的图片和视频文件存到本地，XHS-Downloader 更合适。MediaCrawler 的博主模式需要登录账号。要每周跟踪多个竞品账号，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书用户 ID 和小红书号有什么区别，接口要哪个？](https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [怎么找某个领域的小红书博主，并拿到他们的粉丝数？](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [怎么用 API 查小红书博主的粉丝数、获赞与收藏和笔记数？](https://okdata.online/zh/answers/xiaohongshu-creator-profile-followers/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/JoeanAmier/XHS-Downloader/issues/187

更新于 2026-11-12
