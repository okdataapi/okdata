网页版：https://okdata.online/zh/answers/xiaohongshu-keyword-monitoring-new-notes/

# 怎么监控小红书关键词，每天拿到新发布的笔记？

> 监测小红书上的品牌词或产品词：每天拉取最新笔记，只留过去 24 小时的，已经拿过的笔记不重复付费。

**简短回答：**每天用 okdata 按 sort=latest 搜一次关键词，翻到比上次运行更早的笔记就停。大多数品牌词一天只需要 1 到 3 页，一个关键词每天 $0.045 到 $0.135；10 个关键词每天各翻 2 页，一个月共 $27.00。

你想每天早上拿到一份清单，列出所有新发布的、提到自家品牌、竞品或某个产品名的小红书笔记，好让社媒团队中午前决定回复、转发还是上报。人工搜容易漏，App 里的搜索结果又把以前的热门笔记和新笔记混在一起。每天按最新排序搜一次，翻到上次运行的位置就停，得到的就是这份清单。

## 做法

用[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，参数 `sort=latest`。结果从新到旧排列，每页约 20 篇，每篇带 `published_at`、标题、正文、图片、作者和各项数据。

1. 每天跑一次搜索（新品上市期间可以几小时一次）。
2. 只保留 `published_at` 晚于上次运行时间的笔记。
3. 一旦某页出现更早的笔记，或者出现已经存过的 ID，就停止翻页。

接口没有按日期筛选的参数，其实也用不着：按最新排序，再按时间截断，得到的就是过去 24 小时的笔记。

## 费用

| 方案 | 每天调用 | 每天 | 30 天 |
|---|---|---|---|
| 1 个关键词，通常 1 页 | 1 | $0.045 | $1.35 |
| 10 个关键词，各 2 页 | 20 | $0.90 | $27.00 |
| 新品周：5 个关键词每 4 小时一次 | 30 | $1.35 | — |

## 脚本

```python
import os, requests, datetime as dt

URL = "https://api.okdata.online/v1/xiaohongshu/search/notes"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%S")
params, fresh = {"query": "某品牌 防晒", "sort": "latest"}, []

for _ in range(5):  # 翻页上限
    body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
    items = body["data"]["items"]
    fresh += [n for n in items if n["published_at"] >= since]
    if not body["page"]["has_more"] or (items and items[-1]["published_at"] < since):
        break
    params["cursor"] = body["page"]["next_cursor"]
print(len(fresh), "new notes")
```

放进 cron，再把 `fresh` 推到群里或者写进表格。

## 心里要有数的几件事

- 小红书搜索是模糊匹配，品牌名太短会搜出不相关的笔记。加一个产品词，或者在代码里再按标题和正文过滤一遍。
- 搜索结果里有作者，但没有作者粉丝数。想标出大号发的笔记，用[博主信息](/zh/apis/xiaohongshu/users/get/)查一下作者。
- 每页扣一次费，一页里没有新笔记也照样算一次调用。跑的频率要和关键词的热度匹配。

## 其他选择

舆情监测系统一般也覆盖小红书，带看板和预警，适合完全不想写代码的团队。MediaCrawler 也能用登录账号跑同样的搜索。要把评论和博主也纳入监测，可以看[口碑监测方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量获取小红书笔记数据？](https://okdata.online/zh/answers/xiaohongshu-batch-notes-data/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [小红书 MCP 部署到云服务器上总是超时，能不能不开浏览器？](https://okdata.online/zh/answers/xiaohongshu-mcp-docker-server-timeout/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/xpzouying/xiaohongshu-mcp/issues/214
- https://github.com/xpzouying/xiaohongshu-mcp/issues/661

更新于 2026-11-12
