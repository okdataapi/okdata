网页版：https://okdata.online/zh/answers/xiaohongshu-low-follower-viral-notes/

# 小红书低粉爆文怎么找？有没有每天更新的榜单？

> 按日期和分类取小红书低粉爆文榜，一次 50 篇小账号发的爆款笔记，带作者粉丝数、点赞、收藏、评论和分享。12 月 11 日实测 12 月 9 日的榜：40 篇的作者不到 1000 粉，点赞中位数 3 万。附代码和费用。

**简短回答：**调 okdata 的小红书低粉爆文榜，传起始日期（since）和分类（category），每次 $0.016，最多返回 50 篇笔记，带标题、正文、作者和粉丝数、发布时间、点赞、收藏、评论和分享。我们 12 月 11 日取了 12 月 9 日的综合榜：50 篇里 40 篇的作者不到 1000 粉、15 篇不到 100 粉，点赞中位数 3 万。榜每天 18:00 前后更新前一天的，最多能往前取 28 天。

做小红书的人找对标，最想看的不是大博主，而是粉丝不多、单篇却爆了的笔记：账号起点和自己差不多，选题、标题、封面是怎么做的，更有参考价值。在 App 里靠刷很难系统地找，搜索结果也偏向大号。低粉爆文榜每天把小账号发出的爆款笔记列出来，可以按分类取，往前翻 28 天。

## 实测：12 月 9 日的综合榜

12 月 11 日，用 `since=2026-12-09` 取综合全部分类，返回 50 篇：

| 指标 | 数字 |
|---|---|
| 作者不到 1000 粉 | 40 篇 |
| 作者不到 100 粉 | 15 篇 |
| 作者粉丝数中位数 | 216 |
| 点赞中位数 | 3 万（最低 1 万，最高 8 万） |
| 收藏中位数 | 约 1800 |
| 评论中位数 | 约 1000 |
| 笔记类型 | 50 篇都是图文 |
| 发布日期 | 8 日 8 篇，9 日 42 篇 |

不传日期时默认取 7 天前那天的榜：这次拿到的是 12 月 4 日的榜，50 篇是 3 日、4 日发的，作者粉丝中位数约 470，点赞最高的一篇 17 万，作者只有 6 个粉丝。

两点要知道：

- **前一天的榜要到 18:00 前后才出**。12 月 11 日凌晨传 `since=2026-12-10`，返回是空的。想要最新的榜，傍晚以后取前一天的，或者白天取前天的。
- **数字按小红书显示的取**。小红书把过万的数显示成「1w+」，这类数记为 10000，所以 10000 往往表示「一万多」，不是正好一万。

## 返回和参数

[小红书低粉爆文榜](/zh/apis/xiaohongshu/notes/breakouts/list/)有两个参数，都可以不填：

- `since`：起始日期，YYYY-MM-DD（中国时间），最多往前 28 天，不填是 7 天前。一次最多 50 篇，实测拿到的就是这一天榜上的笔记；
- `category`：分类，中文，共 25 个，默认「综合全部」，其他如美味佳肴、时尚穿搭、化妆美容、居家装修、学习教育、宠物天地、数码科技。

每篇带笔记 ID、链接、标题、正文、图片、作者（昵称和粉丝数）、发布时间、点赞、收藏、评论和分享数。想看某篇的全文和话题标签，用 ID 调[小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)；想看作者主页，用[小红书博主信息](/zh/apis/xiaohongshu/users/get/)。

## 代码：取最近 7 天的榜，按「每个粉丝带来多少赞」排序

```python
import os, csv, datetime, requests

CATEGORY = "美味佳肴"
today = datetime.date.today()
seen, rows = set(), []
for back in range(2, 9):                      # 前天往前 7 天，避开还没出的榜
    day = (today - datetime.timedelta(days=back)).isoformat()
    r = requests.get(
        "https://api.okdata.online/v1/xiaohongshu/notes/breakouts/list",
        headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        params={"since": day, "category": CATEGORY},
        timeout=60,
    )
    for x in r.json()["data"]["items"]:
        if x["id"] in seen:
            continue
        seen.add(x["id"])
        m, a = x.get("metrics") or {}, x.get("author") or {}
        fans = a.get("followers") or 0
        rows.append({
            "榜单日期": day, "标题": x.get("title"), "作者粉丝": fans,
            "点赞": m.get("likes"), "收藏": m.get("favorites"), "评论": m.get("comments"),
            "每粉丝点赞": round((m.get("likes") or 0) / max(fans, 1)), "链接": x.get("url"),
        })

rows.sort(key=lambda r: r["每粉丝点赞"], reverse=True)
with open("breakouts.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

12 月 9 日那张榜，按这个比例算，中位数是每个粉丝带来约 200 个赞。排在最前面的，基本就是靠选题和内容而不是靠账号起量的笔记。

## 费用

| 跑法 | 调用次数 | 费用 |
|---|---|---|
| 1 天、1 个分类 | 1 | $0.016 |
| 最近 7 天、3 个分类 | 21 | $0.336 |
| 往前 28 天、1 个分类 | 28 | $0.448 |
| 再读 20 篇的全文和话题 | 20 | $0.90 |

## 其他办法

只想偶尔找几篇灵感，在小红书里按关键词搜、按最新排序翻翻小号的笔记就行。要每天固定看几个分类、留历史、按数据排序，再用榜单接口。发之前查文案有没有违禁词，见[小红书、抖音文案怎么批量查违禁词](/zh/answers/banned-words-check-post-copy/)；抖音那边的同类榜单见[抖音低粉爆款视频](/zh/answers/douyin-low-fan-viral-videos/)。

## 用到的接口

- [小红书低粉爆文榜](https://okdata.online/zh/apis/xiaohongshu/notes/breakouts/list/) `xiaohongshu.notes.breakouts.list`：$0.016/次 · 每页约 50 条帖子
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [小红书分享链接（xhslink.com）怎么解析成笔记数据？](https://okdata.online/zh/answers/xiaohongshu-note-from-share-link/)
- [怎么导出一个小红书博主主页的全部笔记？](https://okdata.online/zh/answers/xiaohongshu-export-creator-notes/)
- [投放结束后，怎么批量收集小红书笔记的点赞、收藏和评论数？](https://okdata.online/zh/answers/xiaohongshu-note-metrics-after-campaign/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-11）：

- https://www.woshipm.com/share/5902052.html
- https://www.woshipm.com/operate/6089347.html

更新于 2026-12-11
