网页版：https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/

# 小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算

> 小红书笔记和评论通过 API 获取要多少钱：每次调用、每 1,000 条、10,000 条的费用，实测每页条数，以及小红书开放平台为什么给不了笔记和评论。

**简短回答：**在 okdata 上，小红书笔记搜索每次 $0.045，一页最多 20 篇，满页算 1,000 篇是 $2.25；2026-12-18 实测前两页分别回来 9 篇和 19 篇，折合每 1,000 篇约 $3.21。评论每页约 10 条、$0.045，每 1,000 条 $4.50。小红书开放平台是电商平台，不对外提供笔记和评论接口；不同排序方式价格相同。

[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)每次调用 $0.045。一次调用返回一页结果，最多 20 篇笔记，每篇带标题、正文、图片、点赞、收藏、评论数和作者。做竞品笔记库、种草效果复盘、选题调研，用的都是这一个接口。

## 笔记和评论每 1,000 条多少钱

| 要做的事 | 小红书官方接口 | okdata 每次调用 | 每次返回条数（2026-12-18 实测） | okdata 每 1,000 条 |
|---|---|---|---|---|
| 按关键词搜笔记 | 没有：开放平台只服务店铺和给店铺做软件的服务商（订单、商品、物流等） | $0.045 | 9，第二页 19（“防晒霜 推荐”） | 约 $3.21；满页算 $2.25 |
| 一篇笔记下的评论 | 没有对外接口 | $0.045 | 10（一篇有 83 条评论的笔记） | $4.50 |
| 某个博主的全部笔记 | 没有 | $0.035 | 本次未测 | 满页算 $1.75 |

搜索页经常不满：这次第一页只有 9 篇，第二页 19 篇，所以按满页 20 篇算出来的是下限，不是预估。拿 10,000 篇笔记，按 500 到 1,100 次调用准备预算，也就是 $22.50 到 $49.50。评论是小红书任务里最贵的部分：满页算，1,000 条评论的钱够拿 2,000 篇笔记。官方开放平台到底开放什么、谁能入驻，见[小红书开放平台](/zh/answers/xiaohongshu-open-platform-api/)；只想知道有没有官方笔记接口，见[小红书有没有官方 API](/zh/answers/xiaohongshu-official-api/)。

| 服务类型 | 怎么计费 | 1,000 篇笔记怎么算 | 要核对什么 |
|---|---|---|---|
| 按次付费的数据 API | 每次请求一个价，一次请求返回一页 | 单次价格 ÷ 每页篇数 × 1,000 | 一页实际回来多少篇；评论是不是比搜索贵 |
| 按月订阅的数据套餐（单价按额度用满算） | 每月固定费用，含一定数量的调用、积分或条数 | 月费 ÷ 额度能换到的篇数 × 1,000 | 用不满额度时，实际单价会更高 |
| 按结果计费的爬虫平台 | 按每 1,000 条结果计价，有的另收运行时长 | 标价，再加上运行时长或代理等附加费用 | 每次运行有没有最低消费；要不要用你自己登录的账号 |

每一页回来时单独计费，翻三页就付三页的钱，每次的金额在 `meta.billing.amount` 里。其他平台同样口径的对比：[帖子](/zh/answers/social-media-posts-cost-per-1000/)、[评论](/zh/answers/social-media-comments-cost-per-1000/)、[抖音](/zh/answers/douyin-api-cost-per-1000/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=防晒霜 推荐' \
  --data-urlencode 'sort=latest'
```

`sort` 可选 `general`、`latest`、`popular`；`type` 可以只要 `video` 或 `image` 笔记。都不影响价格。

## 小红书其他接口

笔记全文和全部图片：[笔记详情](/zh/apis/xiaohongshu/notes/get/)，每篇 $0.045。评论：[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)，每页约 10 条，$0.045。博主信息和热搜见[小红书接口页](/zh/apis/xiaohongshu/)。

## 怎么省钱

- 搜索结果里已经有点赞、收藏和评论数，只对真正要读全文的笔记调用详情接口。
- 做监测时按 `latest` 排序，翻到已经见过的笔记就停。
- 让模型读结果时用 `fields=id,title,metrics.likes`，省的是 token 而不是调用费，但 token 也要钱。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书开放平台有哪些接口？谁能申请？保证金和限流是多少？](https://okdata.online/zh/answers/xiaohongshu-open-platform-api/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [小红书笔记看点赞还是看收藏？哪个更能看出用户想买](https://okdata.online/zh/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [小红书电商开放平台：首页（工具型应用与自用型应用）](https://open.xiaohongshu.com/) (读取于 2026-12-18)
- [小红书电商开放平台：开发者角色说明](https://open.xiaohongshu.com/document/developer/file/103) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/xpzouying/xiaohongshu-mcp/issues/874

更新于 2026-12-18
