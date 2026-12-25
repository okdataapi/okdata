网页版：https://okdata.online/zh/answers/xiaohongshu-official-api/

# 小红书有没有官方 API 可以搜笔记、读评论？

> 小红书开放平台、蒲公英和广告工具分别能做什么，为什么都不能搜索公开笔记或导出评论，以及实际可行的方案。

**简短回答：**公开内容方面没有。小红书的官方平台服务的是商家、广告主和合作伙伴，围绕的是他们自己的店铺、广告和达人合作，不提供搜索任意笔记或拉取评论的接口。要公开笔记、评论和博主信息，可以用 okdata 按次调用：搜索每页 $0.045，评论每页 $0.045。

产品经理在有人动手写爬虫之前，通常会先问一句：小红书有没有正规的官方 API 可以申请？简单说，官方 API 是有的，但它们管的是你自己在小红书上的生意，不是用来读别人发了什么的。

## 官方渠道覆盖什么

- **小红书开放平台。**面向商家和服务商：店铺商品、订单、售后、物流这类经营操作，按业务申请权限。
- **蒲公英。**品牌找博主、看报价和粉丝画像、下单合作笔记的平台。它是给广告主用的网页平台，数据围绕在平台上达成的合作。
- **聚光和创作中心。**前者是你自己广告的投放报表，后者是你自己账号的数据分析。

从公开文档来看，这些都不支持开发者按关键词搜索全部公开笔记、列出别人账号的笔记，或者导出别人笔记下的评论。很多团队是申请完才发现这一点。

## 获取公开数据的实际路径

okdata 把这层只读数据做成普通的 HTTP API 和 MCP 服务，不用账号，不用签合同，也没有最低消费：

| 任务 | 接口 | 价格 |
|---|---|---|
| 按关键词搜笔记 | [笔记搜索](/zh/apis/xiaohongshu/notes/search/) | 每页约 20 篇，$0.045 |
| 读一篇笔记 | [笔记详情](/zh/apis/xiaohongshu/notes/get/) | $0.045 |
| 评论 | [笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) | 每页约 10 条，$0.045 |
| 博主信息 | [博主信息](/zh/apis/xiaohongshu/users/get/) | $0.022 |

一次典型的试点，搜索 20 页加评论 50 页，共 $3.15。

## 第一次调用

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=咖啡机 推荐'
```

每个平台返回的结构都一样：`data.items` 是数据，`page` 用来翻页，`meta.billing` 写着这次调用花了多少。

## 实话实说的取舍

- 只有公开数据：没有私密笔记，没有粉丝画像，没有报价。这些仍然只在蒲公英里。
- 小红书不公开的字段，比如浏览量，返回 null，原因写在 `meta.unavailable` 里。
- 每页单独计费，没有包月套餐。

## 各自适合什么

在小红书开店，用开放平台。投放达人合作、需要博主的私有数据，用蒲公英。小规模的一次性研究、能接受账号风险，用 MediaCrawler 这类开源爬虫。公开数据要稳定接进产品或每周报表，用按次计费的 API。各平台价格见[价格页](/zh/pricing/)。

小红书开放平台谁能入驻、限流多少、保证金多少，见 [小红书开放平台](/zh/answers/xiaohongshu-open-platform-api/)；笔记和评论每 1,000 条多少钱，见 [小红书笔记搜索 API 多少钱](/zh/answers/xiaohongshu-note-search-api-price/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么在 Cursor 或 Cline 里接入小红书数据的 MCP？](https://okdata.online/zh/answers/cursor-cline-xiaohongshu-mcp/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://dev.to/sami_8858131362756585e4f4/how-to-scrape-rednote-xiaohongshu-data-in-2026-the-complete-guide-25hk

更新于 2026-12-18
