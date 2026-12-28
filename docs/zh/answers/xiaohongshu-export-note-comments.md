网页版：https://okdata.online/zh/answers/xiaohongshu-export-note-comments/

# 怎么把一篇小红书笔记的全部评论导出到 Excel？

> 用 API 翻完一篇小红书笔记下的全部一级评论并存成 CSV：能拿到哪些字段、每 1,000 条评论多少钱，以及条数为什么和 App 里显示的不一样。

**简短回答：**用笔记 ID 调 okdata 的小红书笔记评论接口，一直把游标传回去直到翻完；每页约 10 条，$0.06 一次。1,000 条评论需要 100 次调用，共 $6.00，每条带内容、时间、点赞、回复数和 IP 属地。

竞品有一篇种草笔记下面有 2,000 条评论，你想把它们放进表格，看看用户到底在吐槽什么。App 里往下刷，刷一阵就加载不出来了；用爬虫，常常只拿到前 10 条，或者翻到一半就超时。下面这个办法能稳稳翻到底。评论接口会帮你一页页翻完，再用一小段脚本写成 CSV。

## 用哪个接口

[小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)接口传入笔记 ID，每次返回约 10 条评论，每条有评论内容、发布时间、评论者昵称和 ID、点赞数、楼下回复数，以及小红书展示的 IP 属地。`page.next_cursor` 指向下一页，`page.has_more` 为 false 就说明翻完了。

笔记 ID 是链接里 `/explore/` 后面那串 24 位字符。如果手上只有 xhslink.com 分享短链，先用 `url=` 调一次[笔记详情](/zh/apis/xiaohongshu/notes/get/)，从结果里读出 `id`。

## 费用

| 评论数 | 调用次数 | 费用 |
|---|---|---|
| 200 | 20 | $1.20 |
| 1,000 | 100 | $6.00 |
| 2,000 | 200 | $12.00 |

每一页返回时单独扣费。只想抽样的话，给翻页次数设个上限。

## 脚本：笔记 ID 导出成 CSV

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/note_comments"
HEAD = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
note_id, cursor, max_pages = "6650a1b2000000001e00abcd", None, 200

with open("comments.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["published_at", "author", "text", "likes", "replies", "ip_location"])
    for _ in range(max_pages):
        params = {"id": note_id, **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=HEAD, params=params, timeout=60).json()
        for c in body["data"]["items"]:
            w.writerow([c["published_at"], c["author"]["name"], c["text"], c["likes"], c["replies"], c["ip_location"]])
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
```

用 `utf-8-sig` 编码保存，Excel 打开中文才不会乱码。

## 为什么导出的条数比评论数少

- 笔记上显示的评论数包含楼中楼回复。这个接口返回一级评论，回复只体现在每行的 `replies` 数字里，不逐条列出。
- 被作者或平台隐藏、删除的评论不公开，自然拿不到。
- 评论者的粉丝数这里是 null；值得关注的评论者，可以再用[博主信息](/zh/apis/xiaohongshu/users/get/)查一下。

## 其他办法

只有一篇笔记的话，手动复制也行。MediaCrawler 可以用登录账号连同楼中楼一起抓，前提是你能接受账号风险。如果要对几十篇笔记做评论分析，可以参考[口碑分析方案](/zh/solutions/word-of-mouth/)，从搜索到评论再到汇总，一条流程走完。

## 用到的接口

- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.06/次 · 每页约 10 条评论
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
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cv-cat/Spider_XHS/issues/73
- https://github.com/ReaJason/xhs/issues/45
- https://github.com/cv-cat/Spider_XHS/issues/14

更新于 2026-11-12
