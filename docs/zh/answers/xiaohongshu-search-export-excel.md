网页版：https://okdata.online/zh/answers/xiaohongshu-search-export-excel/

# 怎么把小红书搜索结果导出到 Excel？

> 按关键词逐页调小红书笔记搜索，按笔记 ID 去重，写成 .xlsx。实测 6 页 120 行去重后剩 98 篇；搜索结果的正文只有开头 60 字，全文、话题和 IP 属地要再取详情。附代码和费用。

**简短回答：**对每个关键词调 okdata 的小红书笔记搜索，按游标往下翻页，按笔记 ID 去重后写进 .xlsx。每页约 20 篇，$0.045，1000 行大约 $2.25。搜索结果里的正文只有开头 60 个字左右，要全文、话题标签和 IP 属地，就对挑出来的笔记逐条取详情，每条 $0.045。

周一开会前，老板要一张表：小红书上大家最近怎么聊防晒霜，哪些笔记赞多，谁写的，链接在哪。App 里只能一屏屏地刷，没有导出按钮。网上流传的采集脚本要先登录、贴 cookie，还经常失效，有人跑完打开表格，只有一行表头。这件事拆开就三步：按关键词逐页搜，去重整理，写一个 Excel 打开不出问题的文件。

## 具体步骤

### 1. 逐页搜索

用 `query` 调[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，写法和你在小红书搜索框里输入的一样。可以加 `sort`（`general`、`latest`、`popular`）和 `type`（`video`、`image`）。每页约 20 篇，把 `page.next_cursor` 作为 `cursor` 传回去取下一页，`page.has_more` 变成 false 就到底了。一个词最多能翻多深由小红书决定，见[小红书一个关键词为什么只能搜到两百来篇](/zh/answers/xiaohongshu-search-result-limit/)。

请求时加上 `view=full`，结果里会多出 `ext` 这一组平台字段。其中有 `xsec_token` 的，存下来，后面取详情时带上，读得更快也更稳（[xsec_token 是什么](/zh/answers/xiaohongshu-xsec-token/)）。

### 2. 去重和整理

- **按 `id` 去重。**同一个词往后翻就会出现前面见过的笔记，几个关键词之间也会有重叠。统计时数笔记，不数行。
- **换成北京时间。**`published_at` 是 UTC。不换算的话，北京时间早上 8 点前发的笔记会记到前一天。
- **计数直接用。**点赞、收藏、评论、分享都是整数，不是「1.2万」这样的文字，在 Excel 里能直接排序、求和。小红书不公开浏览数，所以没有这一列。
- **补空标题。**小红书允许笔记不写标题，表格里可以用正文开头补上，筛选时好认。

### 3. 写成 .xlsx

用 openpyxl 写 .xlsx 最省事，中文和表情都不会乱码。笔记 ID 是 24 位的十六进制字符串，用 openpyxl 按字符串写进去，Excel 会原样保留。如果一定要 CSV，用 `utf-8-sig`（带 BOM 的 UTF-8）保存，否则 Windows 上的 Excel 直接双击打开，中文会乱码；已经乱了的，用「数据 > 从文本/CSV」导入时把编码选成 UTF-8。

## 实测：两个关键词各翻 3 页

12 月 9 日，用默认排序搜「防晒霜 推荐」和「敏感肌 防晒」，每个词翻 3 页，一共 6 次调用，花了 $0.27。

| | 防晒霜 推荐 | 敏感肌 防晒 |
|---|---|---|
| 返回行数 | 60 | 60 |
| 第 1、2、3 页里的新笔记 | 20、18、7 | 20、17、17 |
| 去重后 | 45 | 54 |

120 行里只有 1 篇同时出现在两个词下面，去重后是 98 篇。重复主要来自同一个词往后翻：「防晒霜 推荐」第 3 页的 20 篇里，只有 7 篇是前两页没出现过的。

这 98 篇里：

- 图文 62 篇，视频 36 篇；4 篇没有标题。
- 每篇都有发布时间，中位数是 122 天前，最近 7 天发的只有 10 篇，因为默认排序不按时间。要新笔记，用 `sort=latest`。
- 点赞中位数 267，最高 20282，上千的有 27 篇。
- 正文都不超过 60 个字，只有 2 篇带话题标签。挑一篇取详情：正文 520 字，6 个话题标签，还有 IP 属地。

所以搜索结果适合做清单。要看内容、做分类或者让 AI 总结，先在表里挑出值得读的，再取详情。

## 费用

| 导出 | 调用次数 | 费用 |
|---|---|---|
| 1 个关键词翻 5 页（约 100 行） | 5 | $0.225 |
| 5 个关键词各翻 5 页（约 500 行，去重前） | 25 | $1.125 |
| 给挑出来的 50 篇补全文、话题和 IP 属地 | 50 | $2.25 |

## 示例

```python
import os, requests
from datetime import datetime
from zoneinfo import ZoneInfo
from openpyxl import Workbook        # pip install requests openpyxl

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BJ = ZoneInfo("Asia/Shanghai")

def get(path, params):
    return requests.get(API + path, headers=H, params=params, timeout=60).json()

# 第一步：每个关键词翻 3 页，同一篇笔记只留第一次出现的那行
notes = {}
for kw in ["防晒霜 推荐", "敏感肌 防晒"]:
    cursor = None
    for _ in range(3):
        body = get("/v1/xiaohongshu/search/notes",
                   {"query": kw, "view": "full", **({"cursor": cursor} if cursor else {})})
        if body["code"] != "ok":
            raise RuntimeError(body["message"])
        for n in body["data"]["items"]:
            notes.setdefault(n["id"], {**n, "kw": kw})
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

# 第二步：点赞上千的笔记补全文、话题和 IP 属地（view=full，默认视图会把长正文截到 500 字）
for n in notes.values():
    if n["metrics"].get("likes", 0) >= 1000:
        token = (n.get("ext") or {}).get("xsec_token")
        body = get("/v1/xiaohongshu/get/note",
                   {"id": n["id"], "view": "full", **({"xsec_token": token} if token else {})})
        if body["code"] != "ok":
            continue                 # 删了或设了私密的笔记，跳过
        d = body["data"]["item"]
        n["full"] = (d.get("text"), " ".join(d.get("hashtags") or []), (d.get("ext") or {}).get("ip_location"))

wb = Workbook()
ws = wb.active
ws.append(["关键词", "笔记ID", "链接", "类型", "标题", "正文开头", "发布时间（北京）", "点赞", "收藏",
           "评论", "分享", "作者", "作者ID", "xsec_token", "正文全文", "话题", "IP属地"])
for n in notes.values():
    t = n.get("published_at")
    t = datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(BJ).strftime("%Y-%m-%d %H:%M") if t else ""
    m, text = n["metrics"], n.get("text") or ""
    ws.append([n["kw"], n["id"], n["url"], n["type"], n.get("title") or text[:20], text, t,
               m.get("likes"), m.get("favorites"), m.get("comments"), m.get("shares"),
               n["author"]["name"], n["author"]["id"], (n.get("ext") or {}).get("xsec_token"),
               *n.get("full", ("", "", ""))])
wb.save("xiaohongshu_search.xlsx")
print(len(notes), "篇不重复的笔记")
```

## 几个容易踩的坑

- **正文只有开头。**搜索结果里的正文是摘要，最多 60 个字左右，话题标签也基本没有。做内容分析一定要取详情，而且取详情时用 `view=full`，默认的精简视图会把长正文截到 500 字。
- **图片别只存链接。**`images` 里的地址带 `sign` 和 `t` 两个参数，是签名过的链接，这类链接一般过一段时间就打不开了。要留存封面，导出当天就下载。
- **翻页越深，重复越多。**上面的实测里，第 3 页可能大半是旧笔记。要更大的样本，与其一个词翻到底，不如把话题拆成几个更细的词。
- **定期导出用 `sort=latest`。**每天跑一次最新排序，按 `id` 合并进同一张表，攒一个月比一次性大翻要全。

## 相关

- 先不写代码试一下：[小红书搜索](/zh/tools/xiaohongshu-search/)，输入关键词，看小红书自己排在前面的笔记。
- 要的是某篇笔记下的评论：[怎么把一篇小红书笔记的全部评论导出到 Excel](/zh/answers/xiaohongshu-export-note-comments/)。
- 要的是一个博主的全部笔记：[怎么导出一个小红书博主主页的全部笔记](/zh/answers/xiaohongshu-export-creator-notes/)。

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

- [Import or export text (.txt or .csv) files](https://support.microsoft.com/en-us/office/import-or-export-text-txt-or-csv-files-5250ac4c-663c-47ce-937b-339e391393ba) (读取于 2026-12-09)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/) (读取于 2026-12-09)

这个问题出现过的地方（读取于 2026-12-09）：

- https://github.com/cv-cat/Spider_XHS/issues/78

更新于 2026-12-09
