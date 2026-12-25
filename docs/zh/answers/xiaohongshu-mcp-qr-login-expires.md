网页版：https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/

# 有没有不用扫码登录的小红书 MCP？

> 不扫码、不维护 Cookie，让 Claude、Cursor 等 MCP 智能体读取小红书笔记、评论和博主信息。配置方法、费用和限制。

**简短回答：**有。okdata 的 MCP 服务用 API key 读取小红书公开数据，不需要小红书账号，所以没有二维码要扫，也不会半夜掉登录。搜一次笔记 $0.045，约 20 篇；读一篇完整笔记 $0.045；一页评论 $0.045。

只读数据的话，有。开源的小红书 MCP 一般是驱动一个登录了你自己账号的浏览器，登录态一失效，智能体就停了：服务重启要重新扫，碰上设备验证要重新扫，放几天不管也要重新扫。凌晨三点跑的调研任务，没人在电脑前扫码。okdata 的 MCP 服务换了个思路：智能体带着 API key 来要数据，公开页面由我们这边读取，整个过程和你的小红书账号没有关系。

## 智能体能读到什么

- [小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)：按关键词搜笔记，可按综合、最新、最热排序，也能只看视频或图文。
- [小红书笔记详情](/zh/apis/xiaohongshu/notes/get/)：全文、全部图片或视频、点赞、收藏和评论数。传笔记 ID 或链接都行，App 里复制的 xhslink.com 分享链接也可以。
- [小红书笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)：评论正文、点赞和回复数，每页约 10 条。
- [博主信息](/zh/apis/xiaohongshu/users/get/)、博主笔记列表和热点话题，见[小红书接口页](/zh/apis/xiaohongshu/)。

它做不了发笔记、评论、点赞，也看不到你的草稿和私信。凡是要以你的身份操作的事，都离不开你的登录。

## 一轮对话花多少钱

`find` 和 `describe` 两个工具免费，只有 `call` 和 `collect_items` 计费，价格就是 `describe` 显示的那个；`call` 请求到了平台，返回为空、查不到或出错也照常计费。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一个关键词翻 3 页（约 60 篇） | 3 | $0.135 |
| 精读其中 10 篇 | 10 | $0.45 |
| 5 篇笔记各读两页评论 | 10 | $0.45 |
| 以上合计 | 23 | $1.035 |

## 怎么接

Claude Code 的话，把下面这段放进项目根目录的 `.mcp.json`，key 放在环境变量 `OKDATA_API_KEY` 里。Cursor、Cline、Claude Desktop 等客户端的写法见 [MCP 页](/zh/mcp/)。

```json
{
  "mcpServers": {
    "okdata": {
      "type": "http",
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${OKDATA_API_KEY}" }
    }
  }
}
```

接之前想确认 key 能用，可以先手动搜一次：

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营装备" -d sort=latest
```

## 需要知道的限制

- 小红书前台不显示浏览量，所以 `metrics.views` 是 null，`meta.unavailable` 里会写明原因。
- 每翻一页都单独计费。开始前告诉智能体最多读几页，比事后看账单省心。
- 只返回公开笔记。已删除或设为私密的笔记返回 `not_found`，这次调用照常计费。

## 什么时候开源 MCP 更合适

xiaohongshu-mcp 免费，还能以你的身份发笔记、回评论。如果智能体要替你的账号做事，就该用它，扫码登录是这类工具绕不开的代价。如果只是读数据、还要无人值守地跑，用 API key 省事得多。想在本地完整掌控批量采集，MediaCrawler 也是免费的选择，同样要用你的账号登录。更多只读场景见[内容调研方案](/zh/solutions/content-research/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`：$0.045/次
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`：$0.045/次 · 每页约 10 条评论
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`：$0.022/次

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [小红书有没有官方 API 可以搜笔记、读评论？](https://okdata.online/zh/answers/xiaohongshu-official-api/)
- [小红书返回 300011 账号异常，怎么继续采集笔记？](https://okdata.online/zh/answers/xiaohongshu-300011-account-abnormal/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/xpzouying/xiaohongshu-mcp/issues/632
- https://github.com/xpzouying/xiaohongshu-mcp/issues/880
- https://github.com/xpzouying/xiaohongshu-mcp/issues/799

更新于 2026-12-11
