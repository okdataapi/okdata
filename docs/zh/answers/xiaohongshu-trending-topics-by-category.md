网页版：https://okdata.online/zh/answers/xiaohongshu-trending-topics-by-category/

# 人在海外，怎么按行业拿到小红书的热点话题和热门笔记数据？

> 小红书热点话题榜没有分类筛选。人在海外想按行业看热点和热门笔记，可以用蒲公英热门笔记加关键词、盯话题页，再配上带英文的免费榜单。附价格和代码。

**简短回答：**用 okdata 就行，在哪个国家都能调，也不用小红书账号。热点话题榜每次 $0.035，约 20 个话题；蒲公英内容广场热门笔记每次 $0.045，约 34 篇，带阅读、点赞和收藏。没有哪个接口能直接按分类或行业筛，要靠词来收窄：蒲公英热门笔记可以只看和「护肤」这类词有关的，话题笔记返回一个话题页下最热的笔记。每天存一份热点话题，再取 5 个话题页的热门笔记，一个月 $6.30。

伦敦一家代理公司，每周一要给护肤品牌客户交一份中国消费趋势简报。新趋势往往先在小红书冒头，可 App 没有导出，热点话题榜也是什么都混在一起。11 月 16 日那份榜，前三是埃及法老雪糕、一个虚构角色的背景故事、一部剧的剧情，第六是拉布拉多一尾巴扫倒古筝。20 条里没有一条和美妆有关。

所以「按行业看」只能自己搭。下面这些接口都没有分类或行业参数。管用的办法是三样：给自己的行业列一组中文词，盯住这个品类常用的几个话题页，再让大模型把总榜分一遍类。

## 最省事：交给智能体

先接一次：在 Claude、Cursor 或别的客户端里把 https://api.okdata.online/mcp 加成 MCP 服务器（步骤见 [MCP 页](/zh/mcp/)），或者把 [agents.md](/agents.md) 里那句接入说明交给你的智能体。之后直接说人话：

- 「看看小红书近 7 天和护肤有关的热门笔记，标题翻成英文，列出阅读、点赞和收藏。」
- 「拿今天的小红书热点话题，翻成英文，只留美妆、美食和旅行相关的。」
- 「这个话题链接，帮我查浏览量和最热的 10 篇笔记，用英文总结。」

调哪个接口、中文词怎么写、结果怎么翻，智能体自己处理。智能体跑在海外服务器上的情况，见[人在海外，怎么让 AI 读到国内版小红书](/zh/answers/xiaohongshu-data-for-agents-outside-china/)。

## 每个接口能怎么收窄

| 接口 | 怎么收窄 | 返回什么 | 价格 |
|---|---|---|---|
| [热点话题](/zh/apis/xiaohongshu/trends/list/) | 不能收窄，拿回来自己分类 | 约 20 个话题，带排名、热度和搜索链接 | $0.035 |
| [蒲公英热门笔记](/zh/apis/xiaohongshu/pgy/notes/trending/) | `query` 关键词、`board` 榜单、`window` 时间（3d、7d、14d、30d）、`type` 图文或视频 | 每页约 34 篇，带阅读、点赞、收藏、评论和达人粉丝数 | $0.045 |
| [话题笔记](/zh/apis/xiaohongshu/topics/notes/list/) | 一个话题页 ID | 话题页下最热的约 10 篇，带正文 | $0.035 |
| [话题详情](/zh/apis/xiaohongshu/topics/get/) | 一个话题页 ID | 浏览量和页面上显示的讨论人数 | $0.022 |
| [笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 关键词，`sort=popular` | 每页约 20 篇 | $0.045 |

蒲公英是小红书上品牌方找达人合作的平台，内容广场里有热门笔记榜。它的 8 个 `board` 按商业用途分，不按行业分：`hot` 小红书热门（默认）、`seeding` 产品种草、`shop_hot` 电商热门、`shop_promo` 电商推广、`pgy` 蒲公英合作、`leads` 客资收集、`direct_seeding` 种草直达、`app_promo` 应用推广。真正起分类作用的是 `query`，填护肤、彩妆、咖啡、露营、宠物这样的词，按笔记全文匹配。

## 盯一个行业一个月，花多少

任务：每天存一份热点话题，每天取 5 个话题页下的热门笔记，每周查一次这 5 个话题页的浏览量，每周用 3 个行业词各取一次近 7 天的蒲公英热门笔记。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 热点话题，每天一次，30 天 | 30 | $1.05 |
| 5 个话题页下的热门笔记，每天一次 | 150 | $5.25 |
| 5 个话题页的浏览量，每周一次 | 20 | $0.44 |
| 3 个行业词的蒲公英热门笔记，近 7 天，每周一次 | 12 | $0.54 |
| 一个月合计 | 212 | $7.28 |

按次付费，不用订阅。每个接口单独定价，价格写在各自的页面上；新 key 自带 $0.20 试用额度。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

# 1. 一个行业词近 7 天的热门笔记
for n in get("/v1/xiaohongshu/trending/pgy_notes", query="护肤", window="7d",
             fields="title,url,metrics.views,metrics.likes,metrics.favorites,author.followers")[:10]:
    print(n["metrics"]["views"], n["metrics"]["favorites"], n["title"])

# 2. 你盯的话题页下最热的笔记（话题链接里的 24 位 ID）
for topic_id in ["5ee1c0a110694c00010b4ae9"]:
    notes = get("/v1/xiaohongshu/list/topic_notes", id=topic_id, fields="title,text,url,metrics.likes")
    print(topic_id, len(notes), "篇")

# 3. 今天的热点话题，交给大模型按行业分类
topics = get("/v1/xiaohongshu/list/trends", fields="rank,name,heat")
print([t["name"] for t in topics])
```

## 不花钱、带英文的现成数据

- [小红书热点榜](/zh/tools/hot-search/xiaohongshu/)：今天的榜单，每条都有英文，中文原文就在旁边。
- [每周热榜周报](/zh/reports/)：挑出一周里在国内各大热榜上待得最久的话题，写明排到第几，也有英文版。
- [china-trends 仓库](https://github.com/okdataapi/china-trends)：从 2026 年 11 月 12 日起，每天一份小红书榜单 CSV，带机器翻译的 `name_en` 列，引用前先对一下中文原文。攒一个月交给大模型，告诉它你的品类怎么定义，就有了一份品类趋势记录，不用自己跑爬虫。

## 容易卡住的地方

- 热点话题返回的是话题名和搜索链接，不是话题页 ID。想看某个热点下的笔记，就用笔记搜索搜它的名字，`sort=popular`。话题笔记和话题详情要的是话题链接里那串 24 位 ID，每个要盯的话题复制一次就够。
- 蒲公英每个榜最多前 100 篇，加不加关键词都一样。词很窄、时间又只选 3 天，可能只剩几篇。
- 蒲公英热门笔记带阅读数（小红书公开页面不显示浏览量），但只有标题，没有正文。话题笔记有正文，没有阅读数。
- 用中文搜。搜「护肤」比搜 skincare 多得多。
- 两份榜单都不留历史。每天存一份，连同 `meta.fetched_at` 一起存，或者直接从上面的 CSV 起步。

## 相关回答

- 热点话题榜到底是什么，和 App 搜索框里的热搜有什么不同：[小红书热点话题 API](/zh/answers/xiaohongshu-hot-topics-api/)。
- 热门笔记背后的达人和报价：[蒲公英达人数据](/zh/answers/xiaohongshu-pgy-creator-data-api/)。
- 行业关键词下一有新笔记就拿到：[关键词监控](/zh/answers/xiaohongshu-keyword-monitoring-new-notes/)。

找个懂中文、有小红书的同事刷一刷，同样的榜单也能看到，偶尔看一次够用。要是每周都得看、要英文、要进表格或报告，走数据这条路更省事。

## 用到的接口

- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单
- [小红书蒲公英内容广场热门笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/trending/) `xiaohongshu.pgy.notes.trending`：$0.045/次 · 每页约 34 篇笔记
- [小红书话题笔记](https://okdata.online/zh/apis/xiaohongshu/topics/notes/list/) `xiaohongshu.topics.notes.list`：$0.035/次 · 每页约 10 篇笔记
- [小红书话题详情](https://okdata.online/zh/apis/xiaohongshu/topics/get/) `xiaohongshu.topics.get`：$0.022/次
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么搭一个小红书爆款笔记库，用来找选题、拆爆文？](https://okdata.online/zh/answers/xiaohongshu-viral-notes-library/)
- [人在海外，怎么让 AI 读到国内版小红书的数据？](https://okdata.online/zh/answers/xiaohongshu-data-for-agents-outside-china/)
- [有没有获取小红书热点话题的 API？](https://okdata.online/zh/answers/xiaohongshu-hot-topics-api/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-18）：

- https://github.com/DanielZhong24/chinese-bottle-collage/issues/2
- https://github.com/tamnd/xiaohongshu-cli/issues/12
- https://github.com/newsnext/newsnow/issues/289
- https://github.com/FL2744/SUGAR/issues/8

更新于 2026-11-18
