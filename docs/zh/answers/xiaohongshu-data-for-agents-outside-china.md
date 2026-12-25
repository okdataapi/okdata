网页版：https://okdata.online/zh/answers/xiaohongshu-data-for-agents-outside-china/

# 人在海外，怎么让 AI 读到国内版小红书的数据？

> 海外 IP 打开小红书会被跳到 RedNote，注册又要国内手机号。用一个 API key，让海外服务器上的 AI 智能体搜小红书笔记、读全文、看热点。

**简短回答：**别让智能体自己开网页，改成通过接口读小红书：okdata 在任何国家都能返回小红书公开笔记，不需要小红书账号，也不需要国内手机号。按关键词搜一次 $0.045，约 20 篇；热点话题榜每次 $0.035。

一个在新加坡的品牌团队，想让调研智能体每周回答一个问题：国内女生最近在小红书上怎么聊防晒。智能体跑在美国弗吉尼亚的服务器上。基于浏览器的小红书工具从海外 IP 打开会被跳转到 RedNote，注册账号一般又要国内手机号。两个问题一起绕开的办法，是别再让智能体开网页：它调接口，接口去读小红书公开页面，智能体不管跑在哪儿都拿到同样的 JSON。

## 大部分调研靠这三个接口

- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：按关键词搜笔记，可按综合、最新、最热排序。
- [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)：一篇笔记的全文和全部图片，带点赞、收藏、评论数。
- [小红书热点话题](/zh/apis/xiaohongshu/trends/list/)：小红书当下推荐给创作者的话题，带热度。

一定用中文搜。笔记绝大多数是中文写的，搜防晒霜得到的结果比搜 sunscreen 多得多。可以让模型在进来时把英文需求翻成中文关键词，出去时再用英文写总结，并附上中文原句。

## 每周扫一次，花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 10 个中文关键词，各翻 2 页 | 20 | $0.90 |
| 热点话题，一周每天看一次 | 7 | $0.245 |
| 点赞最高的 30 篇读全文 | 30 | $1.35 |
| 整个周度扫描 | 57 | $2.495 |

价格以美元计。余额预充值，海外团队用银行卡就行，支付宝、微信支付也可以；新 key 自带 $0.20 试用额度。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def notes(query, pages=2):
    cursor, out = None, []
    for _ in range(pages):
        params = {"query": query, "sort": "popular",
                  "fields": "id,url,title,text,metrics.likes,metrics.favorites,published_at"}
        if cursor:
            params["cursor"] = cursor
        body = requests.get(API + "/v1/xiaohongshu/search/notes", headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        out += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return out

batch = notes("防晒霜 推荐")
print(len(batch), "篇，交给模型：用英文总结，引用中文原文")
```

## 容易卡住的地方

- 小红书不显示浏览量，`metrics.views` 是 null。排序看点赞、收藏和评论就够了。
- 每翻一页单独计费。周度阅读的话，每个关键词两页通常够用。
- 只返回公开笔记，登录后才能看的内容和私信都拿不到。
- 数据在你调用时实时读取，`meta.fetched_at` 会告诉智能体数据有多新。

## 其他路子

请国内同事用自己的账号手动搜，对一次性的问题往往就够了。国内的会员制数据平台适合想看图表和博主榜单、不想碰原始数据的团队，不过界面是中文的，而且按月付费。不用智能体、只想每天留一份记录的话，可以用开源脚本 [xiaohongshu-keyword-monitor](https://github.com/okdataapi/xiaohongshu-keyword-monitor)：定时记录关键词和品牌号的笔记，报告新笔记和互动涨得最快的笔记。智能体的接入方式见 [MCP 页](/zh/mcp/)，这类问题的更多玩法见[热点与趋势方案](/zh/solutions/trend-research/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么搭一个小红书爆款笔记库，用来找选题、拆爆文？](https://okdata.online/zh/answers/xiaohongshu-viral-notes-library/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/xpzouying/xiaohongshu-mcp/pull/906
- https://github.com/xpzouying/xiaohongshu-mcp/issues/609
- https://github.com/xpzouying/xiaohongshu-mcp/issues/699

更新于 2026-11-20
