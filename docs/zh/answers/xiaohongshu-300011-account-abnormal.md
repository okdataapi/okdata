网页版：https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/

# 小红书返回 300011 账号异常，怎么继续采集笔记？

> 小红书错误码 300011 对爬虫和 MCP 工具意味着什么，为什么问题出在账号上，以及不登录任何账号读取公开笔记的方法。

**简短回答：**300011 表示小红书把你请求背后登录的账号判定为异常，不再给这个账号返回数据。公开笔记仍然可以通过 okdata 读取，不用你的任何账号：笔记搜索每页约 20 篇，$0.045 一次；博主信息每次 $0.022。

爬虫或者 xiaohongshu-mcp 这类 MCP 工具一直用你账号的 Cookie 拉笔记，某天早上所有请求都返回 `{"code": 300011, "success": false}`，或者工具提示账号异常、请切换账号。数据本身还是公开的，变的是小红书把这个账号当成了机器人，这个错误码跟着账号走，和你的代码写得好不好关系不大。它经常和 300012、300013 一起出现，后两个分别指向 IP 和请求频率。对公开笔记来说，办法就是干脆不再依赖账号。

## 别再依赖账号

重新登录或者再买个号，只是把倒计时重新开始。如果你的任务只是读公开笔记和博主主页，交给一个替你取数的 API，账号就不在链路里了。okdata 只需要一个 API key，小红书那边看不到你的任何账号，也就没有东西可以被风控。

- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：按关键词搜，可按最新或最热排序。
- [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)：按笔记 ID 或链接取。
- [小红书博主信息](/zh/apis/xiaohongshu/users/get/)：粉丝数、获赞与收藏、笔记数。

## 每天跑一次要多少钱

假设每天盯 3 个关键词，再看 10 个博主。

| 每日任务 | 调用次数 | 费用 |
|---|---|---|
| 3 个关键词，各翻 2 页 | 6 | $0.27 |
| 10 个博主信息 | 10 | $0.22 |
| 一天合计 | 16 | $0.49 |
| 三十天 | 480 | $14.70 |

参数错误这类还没请求平台就被拦下的调用不扣费；请求到了平台的，出错也照常计费。24 小时内带同一个 `Idempotency-Key` 重发已经成功的请求，直接拿回存好的结果，不再扣费。

## Python 示例

```python
import os, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/user",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456"},
    timeout=60,
)
body = r.json()
print(body["data"]["item"]["followers"], body["meta"]["billing"]["amount"])
```

出错时返回里有 `charged` 和 `retry` 两个字段，程序据此判断是等一会儿重试还是先改参数。完整列表见[错误码说明](/zh/docs/errors/)。

## 换来的代价

- 需要登录的东西都拿不到：自己的首页推荐、私密笔记、私信、发帖。这里只有只读的公开数据。
- 浏览量拿不到。小红书前台不展示，`metrics.views` 为 null，`meta.unavailable` 会说明原因。
- 楼中楼不便宜。评论接口返回一级评论，每条带回复数；楼中楼要用[评论回复](/zh/apis/xiaohongshu/comments/replies/list/)单独取，每次约 5 条，$0.035，只给要紧的评论拉就行。

如果你确实需要用账号发帖或回复评论，那部分继续用登录态工具，并且把频率压到很低，这是避开 300011 的唯一办法。只读的部分，可以参考[竞品监测方案](/zh/solutions/competitor-monitoring/)里每天定时跑的做法。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次
- [小红书评论回复](https://okdata.online/zh/apis/xiaohongshu/comments/replies/list/) `xiaohongshu.comments.replies.list`：$0.035/次 · 每页约 5 条评论

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书有没有官方 API 可以搜笔记、读评论？](https://okdata.online/zh/answers/xiaohongshu-official-api/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cv-cat/Spider_XHS/issues/109
- https://github.com/xpzouying/xiaohongshu-mcp/issues/877

更新于 2026-12-12
