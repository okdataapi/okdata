网页版：https://okdata.online/zh/answers/xiaohongshu-open-platform-api/

# 小红书开放平台有哪些接口？谁能申请？保证金和限流是多少？

> 小红书开放平台是电商开放平台：订单、商品、库存、物流、财务接口，只对企业服务商和企业店铺开放，服务商按类目交 1–2 万元保证金，没有笔记搜索和评论接口。

**简短回答：**小红书开放平台（open.xiaohongshu.com）是电商开放平台，接口覆盖订单、售后、商品、库存、物流、财务等店铺经营数据，只对企业资质的软件服务商和企业店铺开放，接口列表里没有搜索笔记、读取评论的接口；要拿公开笔记和评论，okdata 按次收费，笔记搜索每页 $0.045，评论每页 $0.045。入驻服务市场的服务商还要按类目缴存保证金，比如打单工具 1 万元、企业 ERP 2 万元，多款应用累加；新对接的服务商默认限流为每个应用 100 次/秒。

不少人第一次听说“小红书有开放平台”，是在想批量看笔记、导出评论的时候。打开 open.xiaohongshu.com，页面标题写的是“电商开放平台”：它服务的是店铺经营，ERP、打单、搬家上货、进销存，和笔记、评论、达人数据不是一回事。下面按官方文档整理它的接口范围、入驻条件、限流和保证金，读取日期 2026-12-18。

## 小红书开放平台官方接口的门槛、额度和费用（官方文档，2026-12-18 读取）

| 项目 | 官方规定 | 出处 |
|---|---|---|
| 平台定位 | 两类应用：工具型应用面向开发者，店铺授权后为店铺提供 ERP、打单、搬家上货、进销存；自用型应用面向店铺，开发自有系统对接，实现定制化功能 | [开放平台首页](https://open.xiaohongshu.com/) |
| 接口范围 | 公共 API、订单 API、售后 API、商品 API、库存 API、素材中心 API、物流 API、财务 API、即时零售 API、会员通 API、供货商 API | [API 文档](https://open.xiaohongshu.com/document/api) |
| 谁能入驻 | 软件服务商：在中国大陆注册、登记状态为存续的企业，成立 1 年以上，营业执照经营范围包含计算机系统集成、网络及软硬件技术开发、技术转让、技术咨询、技术服务中至少一项，且不在经营异常名录；商家自研：有企业资质的小红书店铺，应用仅限自有店铺使用，店铺不能是个人或个体工商户，且处于正常经营状态 | [开发者角色说明](https://open.xiaohongshu.com/document/developer/file/103) |
| 注册流程 | 邮箱注册；创建应用前必须先完成资质审核；商家自研要用店铺主账号绑定 | [开发者指南](https://open.xiaohongshu.com/document/developer) |
| 限流 | 开放平台 SLA 可用性 99.9%；新对接的服务商默认每个应用 100 次/秒，方法维度默认 200 次/秒；已对接的服务商按历史最大 QPS 的 1.5 倍（应用维度）和 2.5 倍（方法维度）设限；大促可提前报备提升 | [接口限流说明](https://open.xiaohongshu.com/document/developer/file/292) |
| 保证金 | 入驻服务市场的服务商按类目缴存：企业 ERP、跨境企业 ERP 各 20,000 元；一键搬家、商品优化、打单工具、订单处理、直播工具、图片工具、仓储管理各 10,000 元；发布多款应用累加，例如一款打单工具加一款一键搬家应缴 2 万元 | [保证金要求](https://open.xiaohongshu.com/document/developer/file/110) |
| 按次调用费 | 以上文档没有列出按次调用价格 | — |

接口列表里没有笔记、评论、搜索、达人这几类。达人合作、广告投放那几套官方工具能不能拿笔记和评论，另见[小红书有没有官方 API 可以搜笔记、读评论？](/zh/answers/xiaohongshu-official-api/)。

## 什么时候官方接口就够用

- 你在小红书开店，要把订单、售后、库存、物流接进自己的 ERP 或仓储系统：用商家自研角色，接口就是为这个准备的。
- 你是软件公司，给小红书商家做 ERP、打单、上货工具，准备上架服务市场：走软件服务商角色，按类目备好保证金。
- 你的调用量在每秒 100 次的默认限流以内，大促前记得报备。

如果你要的是公开笔记、评论区、博主主页，用来做选题、竞品、舆情或达人筛选，开放平台帮不上：没有这类接口，资质也要求企业主体。

## 同样的活在 okdata 上花多少

okdata 按次收费，不用资质审核，不交保证金，新 key 自带 $0.20 试用额度：

| 要做的事 | 接口 | 花费 |
|---|---|---|
| 一个关键词搜一页笔记 | [笔记搜索](/zh/apis/xiaohongshu/notes/search/) | $0.045，每页最多 20 条 |
| 10 个关键词各搜一页 | 笔记搜索 ×10 | $0.45 |
| 一篇笔记的 100 条评论 | [笔记评论](/zh/apis/xiaohongshu/notes/comments/list/) ×10 | $0.45 |
| 一个博主最近 100 篇笔记 | [博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/) ×5 | $0.175 |

2026-12-18 实测：搜“防晒霜 推荐”，第一页返回 9 条，第二页 19 条，每页都是 $0.045。每 1,000 条笔记和评论怎么算，见[小红书笔记搜索 API 多少钱？](/zh/answers/xiaohongshu-note-search-api-price/)。

## 试一下

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=防晒霜 推荐" \
  -d sort=popular
```

返回一页笔记，含标题、文案摘要、作者、发布时间和点赞、评论、收藏数。拿到笔记 id，再用[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)翻页取评论。

## 相关

- [小红书有没有官方 API 可以搜笔记、读评论？](/zh/answers/xiaohongshu-official-api/)
- [小红书笔记搜索 API 多少钱？](/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书数据 API 对比](/zh/compare/xiaohongshu-data-apis/)
- [官方 API 和数据 API 怎么选](/zh/compare/official-apis-vs-data-apis/)

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [小红书有没有官方 API 可以搜笔记、读评论？](https://okdata.online/zh/answers/xiaohongshu-official-api/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [小红书电商开放平台首页](https://open.xiaohongshu.com/) (读取于 2026-12-18)
- [小红书电商开放平台：API 文档](https://open.xiaohongshu.com/document/api) (读取于 2026-12-18)
- [小红书电商开放平台：开发者指南](https://open.xiaohongshu.com/document/developer) (读取于 2026-12-18)
- [小红书电商开放平台：接口限流说明（v1.0，2024-09-14）](https://open.xiaohongshu.com/document/developer/file/292) (读取于 2026-12-18)
- [小红书电商开放平台：开发者角色说明](https://open.xiaohongshu.com/document/developer/file/103) (读取于 2026-12-18)
- [小红书电商开放平台：小红书服务市场保证金要求](https://open.xiaohongshu.com/document/developer/file/110) (读取于 2026-12-18)

这个问题出现过的地方（读取于 2026-12-18）：

- https://open.xiaohongshu.com/
- https://open.xiaohongshu.com/document/developer/file/292

更新于 2026-12-18
