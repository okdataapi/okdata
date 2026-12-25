网页版：https://okdata.online/zh/answers/xiaohongshu-viral-notes-library/

# 怎么搭一个小红书爆款笔记库，用来找选题、拆爆文？

> 把同赛道的小红书爆款笔记整理成一张表：蒲公英热门榜、按最热搜索、话题页、联想词，再读全文拆标题、封面和结构。先讲不写代码的做法，再给 Python 代码和费用。

**简短回答：**不会写代码也能搭。在豆包工作、WorkBuddy、扣子或 Claude 里接一次 okdata，然后直接说“找出最近 30 天「早八妆容」点赞最高的 20 篇笔记，按标题套路、封面类型、正文结构分类，存成表格”。助手会去读蒲公英热门笔记榜（每页 $0.045，约 34 篇，带阅读、点赞和收藏）、按最热搜索笔记（每页 $0.045），再逐篇读全文（每篇 $0.045）。按榜单翻 3 页、搜索 2 页、读 20 篇全文算，这一问共 $1.125。

做美妆的博主，每周要定三个选题。刷到爆款就点收藏，收藏夹越攒越乱：这篇为什么火、标题怎么起的、封面长什么样，过两周再看全忘了。爆款笔记库就是把这些笔记连同数据放进一张表：链接、标题、点赞、收藏、评论、发布时间，再加几列你自己的拆解。攒到几十篇，规律自己就浮出来了。

手动抄一篇要一两分钟，还容易漏。下面先讲不写代码的做法，再给想自己跑脚本的人一段 Python。

## 不写代码：在常用的助手里接一次

挑一个你每天在用的入口，按对应的接入页接一次就行：

- **豆包**：在豆包客户端的“工作”里新建自定义连接器，填 MCP 地址和请求头。普通豆包聊天目前没有添加插件的地方。步骤见[豆包接入页](/zh/integrations/doubao/)。
- **WorkBuddy**：侧边栏“插件”→“MCP 服务器”→“配置 MCP”，把一段配置写进 `mcp.json`。见 [WorkBuddy 接入页](/zh/integrations/workbuddy/)。
- **扣子**：在扣子开发平台建一个 MCP 类型的插件，发布后加进你的智能体。见[扣子接入页](/zh/integrations/coze/)。
- **Claude**：加一个自定义连接器，登录授权就能用，不用复制 key。见 [Claude 接入页](/zh/integrations/claude/)。

豆包、WorkBuddy 和扣子要填 okdata 的 key，怎么拿见[快速开始](/zh/docs/quickstart/)，新 key 自带 $0.20 试用额度。接好以后，直接说人话：

- “找出最近 30 天「早八妆容」点赞最高的 20 篇笔记，按标题套路、封面类型、正文结构分类，存成表格。开始前先告诉我要花多少钱。”
- “「早八妆容」在小红书搜索框里会联想出哪些词？挑 5 个和通勤有关的，每个词搜一页最热笔记，合进同一张表。”
- “这是一个话题链接，把它下面最热的 10 篇笔记的标题按数字清单、避坑、前后对比、提问几类分一下。”

助手把结果整理成表格，复制进你常用的表格工具，就是笔记库的第一版。之后每周让它补一次。

## 每个接口在库里管什么

| 接口 | 用来做什么 | 返回什么 | 价格 |
|---|---|---|---|
| [蒲公英热门笔记](/zh/apis/xiaohongshu/pgy/notes/trending/) | 近 3、7、14 或 30 天的热门榜，`query` 可以只看和某个词有关的 | 每页约 34 篇：标题、发布时间、阅读、点赞、收藏、评论、图片、达人粉丝数，没有正文 | $0.045 |
| [笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 一个词下最热的笔记，`sort=popular` | 每页约 20 篇，带图片和作者 | $0.045 |
| [话题笔记](/zh/apis/xiaohongshu/topics/notes/list/) | 一个话题页下最热的笔记 | 约 10 篇，带正文、互动数和话题标签 | $0.035 |
| [搜索联想词](/zh/apis/xiaohongshu/keywords/related/) | 扩词：搜索框给出的联想词 | 约 10 个词和名次，没有指数 | $0.022 |
| [笔记详情](/zh/apis/xiaohongshu/notes/get/) | 拆解用：全文和全部图片 | 一篇笔记，带点赞、收藏、评论数 | $0.045 |
| [热点话题](/zh/apis/xiaohongshu/trends/list/) | 看平台当下推给创作者的话题，找新方向 | 约 20 个话题，带热度 | $0.035 |

笔记搜索没有时间参数。要“最近 30 天”，要么用蒲公英热门笔记的 `window=30d`，要么搜出来以后按 `published_at` 筛。

## 一个赛道建库，花多少

设定：围绕「早八妆容」建库。2 个种子词取联想词，挑 5 个关键词，各搜 2 页最热笔记、各取一页近 30 天的蒲公英热门，再看 3 个常用话题页和当天的热点话题，最后挑点赞最高的 50 篇读全文。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 2 个种子词的联想词 | 2 | $0.044 |
| 5 个关键词，各搜 2 页最热 | 10 | $0.45 |
| 5 个关键词，各取一页近 30 天蒲公英热门 | 5 | $0.225 |
| 3 个话题页的热门笔记 | 3 | $0.105 |
| 当天的热点话题 | 1 | $0.035 |
| 点赞最高的 50 篇读全文 | 50 | $2.25 |
| 建一次库 | 71 | $3.109 |
| 每周照这样补一次，一个月 4 次 | 284 | $12.436 |

按次付费，不用订阅，每个接口单独定价，价格写在各自的页面上。

## 代码：把爆款笔记攒成一张 CSV

每个关键词先取近 30 天的蒲公英热门，再搜 2 页最热笔记，同一篇只留一份，按点赞排序后取前 20 篇读全文。最后三列留给大模型或你自己填。

```python
import csv, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
KEYWORDS = ["早八妆容", "通勤妆", "伪素颜"]
TOP = 20  # 每个词读多少篇全文
F = "id,url,title,published_at,metrics.likes,metrics.favorites,metrics.comments,metrics.views"

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

def candidates(word, pages=2):
    # 蒲公英近 30 天热门榜放前面，它带阅读数
    notes = get("/v1/xiaohongshu/trending/pgy_notes", query=word, window="30d", fields=F)["data"]["items"]
    cursor = None
    for _ in range(pages):
        params = {"query": word, "sort": "popular", "fields": F, **({"cursor": cursor} if cursor else {})}
        body = get("/v1/xiaohongshu/search/notes", **params)
        notes += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return notes

rows = []
for word in KEYWORDS:
    seen = {}
    for n in candidates(word):
        seen.setdefault(n["id"], n)  # 同一篇只留一份
    best = sorted(seen.values(), key=lambda n: n["metrics"]["likes"] or 0, reverse=True)[:TOP]
    for n in best:
        full = get("/v1/xiaohongshu/get/note", id=n["id"], fields="text,images")["data"]["item"]
        m = n["metrics"]
        rows.append({"关键词": word, "标题": n["title"], "链接": n["url"], "发布时间": n["published_at"],
                     "点赞": m["likes"], "收藏": m["favorites"], "评论": m["comments"], "阅读": m.get("views"),
                     "封面": (full.get("images") or [""])[0], "正文": full.get("text", ""),
                     "标题套路": "", "封面类型": "", "正文结构": ""})

with open("爆款笔记库.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows), "篇入库")
```

`utf-8-sig` 让 Excel 直接打开不乱码。把这张表交给大模型，说清楚分类口径（比如标题套路分数字清单、避坑、前后对比、提问四类），后三列它就能填上。

## 容易踩的坑

- **点赞、收藏是读取那一刻 App 上显示的数。** 过几天还会涨。每条记下读取时间（返回里的 `meta.fetched_at`），隔一阵再读一次详情，就能看出哪些是长尾爆款。
- **小红书公开页面不显示浏览量。** 笔记搜索和笔记详情里 `metrics.views` 是 null。只有蒲公英热门榜带阅读数，可它只给标题，正文要再用笔记详情读。
- **蒲公英每个榜最多前 100 篇。** 词很窄、时间只选 3 天时，可能只剩几篇。
- **视频笔记的详情只给封面**，不给视频文件。拆视频笔记看标题、封面和正文文案。
- **用中文词搜。** 联想词接口给的是小红书搜索框自己的联想，比拍脑袋想出来的词更贴近平台上的说法。
- **学套路，不搬内容。** 库是用来看标题怎么起、封面怎么排、正文怎么分段的。把别人的笔记改几个字发出去不行，小红书的《社区公约》要求尊重他人及其劳动成果。图片和文字留在库里自己拆解用，别直接拿去发。
- **一定留着笔记链接。** 回头复盘、给团队讲解都靠它。笔记被删后详情会返回 `not_found`，表里那一行留着当记录就好。

## 相关回答

- 按行业看热点和热门笔记：[按行业拿小红书热点数据](/zh/answers/xiaohongshu-trending-topics-by-category/)。
- 热点话题榜和 App 搜索热搜有什么不同：[小红书热点话题 API](/zh/answers/xiaohongshu-hot-topics-api/)。
- 主页上的“获赞与收藏”到底怎么算：[获赞与收藏](/zh/answers/xiaohongshu-likes-and-collects/)。

## 用到的接口

- [小红书蒲公英内容广场热门笔记](https://okdata.online/zh/apis/xiaohongshu/pgy/notes/trending/) `xiaohongshu.pgy.notes.trending`：$0.045/次 · 每页约 34 篇笔记
- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书话题笔记](https://okdata.online/zh/apis/xiaohongshu/topics/notes/list/) `xiaohongshu.topics.notes.list`：$0.035/次 · 每页约 10 篇笔记
- [小红书搜索联想词](https://okdata.online/zh/apis/xiaohongshu/keywords/related/) `xiaohongshu.keywords.related`：$0.022/次 · 每页约 10 条结果
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [人在海外，怎么按行业拿到小红书的热点话题和热门笔记数据？](https://okdata.online/zh/answers/xiaohongshu-trending-topics-by-category/)
- [人在海外，怎么让 AI 读到国内版小红书的数据？](https://okdata.online/zh/answers/xiaohongshu-data-for-agents-outside-china/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-19）：

- https://www.woshipm.com/pmd/6462760.html
- https://www.woshipm.com/ai/6276980.html
- https://www.chinanews.com.cn/business/2021/04-21/9459951.shtml
- https://pgy.xiaohongshu.com/

更新于 2026-11-19
