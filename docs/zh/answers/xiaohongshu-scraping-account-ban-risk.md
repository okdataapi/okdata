网页版：https://okdata.online/zh/answers/xiaohongshu-scraping-account-ban-risk/

# 爬小红书数据会被封号吗？

> 为什么用来跑爬虫的小红书账号会被限流、提示异常甚至永久封禁，常见的预警信号，以及不拿任何账号冒险也能采集公开笔记和评论的办法。

**简短回答：**会。跑爬虫的账号轻则被限流、提示检测到自动化操作，重则永久封禁，量越大风险越高。稳妥的做法是让账号完全不参与采集：okdata 不需要登录小红书就能读取公开笔记和评论，搜索每页 $0.045，评论每页 $0.06。

会，而且这是这类项目最常见的结局。品牌运营为了写新品复盘，用公司号登录爬虫去拉评论，几百个请求之后，App 里弹出检测到自动化操作的提示，搜索用不了，严重的直接永久封号。开源爬虫的 issue 区几乎每个月都有人反馈，有的只是快速浏览笔记、保存了几个视频就被提示。具体的红线在哪里，小红书以外没人说得清，而且它一直在变。

## 让账号离开采集环节

真正管用的原则是：不要用你在乎的账号采数据，最好什么账号都不用。okdata 在自己这边获取小红书公开数据，再以 JSON 返回给你。你发出去的只有 API key，没有 Cookie，品牌号和个人号都不会出现在任何一次请求里。

- [笔记搜索](/zh/apis/xiaohongshu/notes/search/)：任意关键词，每页约 20 篇。
- [笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)：每页约 10 条，带点赞数和回复数。
- [笔记详情](/zh/apis/xiaohongshu/notes/get/)：一篇笔记的全文和图片。

## 做一份新品复盘要花多少

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 找 100 篇相关笔记 | 搜索 5 页 | $0.225 |
| 前 20 篇各取 50 条评论 | 评论 100 页 | $6.00 |
| 合计 | 105 次 | $6.225 |

不用养号，不用代理，也不用接打码平台。每翻一页扣一次，停止翻页就不再扣费。

## 调用示例

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/list/note_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6650a1b2000000001e00abcd'
```

笔记 ID 就是笔记链接里 `/explore/` 后面那串 24 位字符。

## 能力边界

- 只有公开数据。未登录访客看不到的内容，这里也拿不到。
- 评论的楼中楼回复不返回，每条一级评论会带上回复数。
- 小红书不展示浏览量，`metrics.views` 一律为 null。

## 如果还是想自己爬

小规模的研究任务用 MediaCrawler 这类开源工具没问题。注意几点：用一个丢了也不心疼的小号，节奏放慢，在正常作息时间跑，一出现验证码或异常提示当天就停。如果数据要支撑每周的报表或者某个产品功能，按次付费通常比不停换号便宜。评论报告具体怎么做，可以看[口碑分析方案](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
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

- https://github.com/xpzouying/xiaohongshu-mcp/issues/728

更新于 2026-11-12
