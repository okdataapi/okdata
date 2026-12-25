网页版：https://okdata.online/zh/answers/xiaohongshu-note-metrics-after-campaign/

# 投放结束后，怎么批量收集小红书笔记的点赞、收藏和评论数？

> 给一批小红书投放笔记拉取当前的点赞、收藏、评论和分享数，再加上博主粉丝数，用来做投放复盘。

**简短回答：**把笔记链接或 ID 列成清单，逐篇调用 okdata 的小红书笔记详情接口，每篇 $0.045；每个博主再调一次博主信息（$0.022）拿粉丝数。30 篇笔记在第 1、7、30 天各查一次，加上博主信息，共 $4.71。

投放结束了：30 个博主，30 篇笔记，品牌方要一份复盘，每篇的点赞、收藏、评论、分享，再加每个博主的互动率。通常是有人拿着手机一篇篇点开，把数字敲进表格，一周后再来一遍。写个脚本，一分钟就做完，还能把快照存下来。

## 用到的接口

- [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)，按 `id` 或 `url`（xhslink.com 短链也行）：点赞、收藏（`favorites`）、评论、分享、发布时间、标题和作者用户 ID。
- [小红书博主信息](/zh/apis/xiaohongshu/users/get/)，每个博主一次：粉丝数，用来算每粉丝互动。

## 费用

| 报表 | 调用次数 | 费用 |
|---|---|---|
| 30 篇笔记，查一次 | 30 | $1.35 |
| 加 30 个博主信息 | 60 | $2.01 |
| 30 篇在第 1、7、30 天各查一次，博主查一次 | 120 | $4.71 |

## 脚本

```python
import csv, os, requests, datetime as dt

API = "https://api.okdata.online"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
links = ["http://xhslink.com/a/AbCdEf", "https://www.xiaohongshu.com/explore/6650a1b2000000001e00abcd"]

with open(f"campaign-{dt.date.today()}.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["note_id", "author_id", "likes", "saves", "comments", "shares", "followers"])
    for link in links:
        n = requests.get(API + "/v1/xiaohongshu/get/note", headers=HEAD, params={"url": link}, timeout=60).json()["data"]["item"]
        u = requests.get(API + "/v1/xiaohongshu/get/user", headers=HEAD, params={"id": n["author"]["id"]}, timeout=60).json()["data"]["item"]
        m = n["metrics"]
        w.writerow([n["id"], n["author"]["id"], m["likes"], m["favorites"], m["comments"], m["shares"], u["followers"]])
```

同一个博主出现两次时，把他的信息缓存起来，别重复调用。

## 公开 API 给不了的

- **阅读量和曝光。**小红书不公开浏览量，`metrics.views` 为 null。阅读、曝光以及自然流量和付费流量的拆分，在品牌方的蒲公英或广告报表里。
- **被删的笔记。**博主删掉的笔记返回 `not_found`（照常计费）。之前的快照要留好，那就是笔记发布过的证据。
- **历史数据。**数字都是调用那一刻的。每次快照都带上日期存下来。

## 其他做法

如果投放是在蒲公英下的单，订单报表里有每篇笔记的阅读和人群数据，应该作为主要来源；公开数据可以拿来交叉核对，也能覆盖不在蒲公英里的笔记。如果想把竞品的投放也一起定期复盘，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [小红书低粉爆文怎么找？有没有每天更新的榜单？](https://okdata.online/zh/answers/xiaohongshu-low-follower-viral-notes/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [小红书分享链接（xhslink.com）怎么解析成笔记数据？](https://okdata.online/zh/answers/xiaohongshu-note-from-share-link/)
- [怎么导出一个小红书博主主页的全部笔记？](https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ReaJason/xhs/issues/107

更新于 2026-11-12
