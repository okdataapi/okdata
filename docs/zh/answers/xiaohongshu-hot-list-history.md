网页版：https://okdata.online/zh/answers/xiaohongshu-hot-list-history/

# 小红书热榜的历史记录去哪里查？

> 小红书只展示此刻的热榜。去哪里看前几天、前几周的榜单，自己按天存档要花多少钱，以及我们 21 天存档里看到的规律：七成笔记只上榜一天。

**简短回答：**小红书 App 只展示当前热榜，过去的榜单要靠有人持续存。okdata 每天存一份小红书热榜，按日期免费查看：[小红书热榜存档](/zh/tools/hot-search/xiaohongshu/)。想自己存，[小红书热榜接口](/zh/apis/xiaohongshu/trends/list/)一次调用拿整张榜，$0.035；每天一次，一年 $12.775。

想知道上周哪些笔记上过小红书热榜，或者确认自家那篇爆文当时排到第几，App 里是找不到的：热榜只显示此刻的样子，一篇笔记掉下去，就从榜上消失了。能查到的历史，都是当时有人每天把榜单存了下来。

## 直接看现成的存档

我们从 2026 年 11 月 12 日起，每天存一份小红书热榜，按日期公开：

- 最新一天：[小红书热榜](/zh/tools/hot-search/xiaohongshu/)
- 指定日期：把日期加在后面，比如 `/zh/tools/hot-search/xiaohongshu/2026-12-05/`

每条记录有排名、笔记标题和笔记链接，看历史不用注册。存档有缺口：11 月 27 日、11 月 29 日到 12 月 2 日这 5 天没有存下来。

## 21 天存档里看到的规律

截至 12 月 7 日，存档里有 21 天、380 个榜位，对应 238 篇不同的笔记。

| 在榜天数 | 笔记数 | 占比 |
|---|---|---|
| 1 天 | 168 | 71% |
| 2 天 | 16 | 7% |
| 3 天 | 45 | 19% |
| 4 天 | 6 | 3% |
| 7 天 | 3 | 1% |

七成笔记只上榜一天，第二天就看不到了。所以想追热点，每天至少看一次；隔几天再看，大部分已经错过。

在榜最久的三篇都连续待了 7 天（11 月 14–22 日之间），都是实用教程或日常场景：自制苹果糖、冬季车窗除雾、和朋友出去玩的日常。名次也稳，除雾那篇一直在第 7 到第 14 名之间。这类「冬天马上用得上」的内容，比一次性的新闻更容易留在榜上。

## 自己存档

要更密的频率，或者要从某天开始一直记，可以自己拉。[小红书热榜接口](/zh/apis/xiaohongshu/trends/list/)一次调用返回整张榜单：

| 频率 | 每月调用 | 每月 | 每年 |
|---|---|---|---|
| 每天一次 | 30 | $1.05 | $12.775 |
| 每 6 小时一次 | 120 | $4.20 | $51.10 |
| 每小时一次 | 720 | $25.20 | $306.60 |

```python
# crontab: 0 9 * * *  python3 archive_xhs_hot.py
import json, os, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/list/trends",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=60,
)
body = r.json()
if body["code"] == "ok":
    with open("xhs_hot.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": body["meta"]["fetched_at"], "items": body["data"]["items"]}, ensure_ascii=False) + "\n")
```

## 限制

- 不能回溯。开始记录之前的榜单，接口给不了；早于 11 月 12 日的，我们的存档也没有。
- 小红书热榜给的是笔记，不带热度值，只能看排名和在榜天数。
- 只有主榜，没有分类榜。

新 key 自带 $0.20 试用额度，够每天存一份存很久。[在控制台拿一个 key](/zh/console/)。其他平台的热榜存了多久、留得多久，可以看[中国各平台热点能火多久](/zh/answers/china-trending-topics-how-long/)。

## 用到的接口

- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [一个话题能在微博热搜停留多久？与小红书、抖音相比如何？](https://okdata.online/zh/answers/weibo-hot-search-one-day-topics/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-07）：

- https://github.com/ctts/TopSearch/issues/6

更新于 2026-12-07
