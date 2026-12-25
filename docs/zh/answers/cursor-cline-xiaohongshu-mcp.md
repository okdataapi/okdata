网页版：https://okdata.online/zh/answers/cursor-cline-xiaohongshu-mcp/

# 怎么在 Cursor 或 Cline 里接入小红书数据的 MCP？

> 一个远程 MCP 服务，让 Cursor 或 Cline 能搜小红书笔记、读评论、查博主，key 放在环境变量里。配置写法、费用和限制。

**简短回答：**在 Cursor 的 mcp.json 或 Cline 的 MCP 设置里，把 okdata 的 https://api.okdata.online/mcp 加成远程服务，请求头带上你的 key。之后智能体就能搜小红书笔记（每页 $0.045）、读评论（每页 $0.045）、查博主（每次 $0.022），全程不用登录小红书。

问这个问题的通常是两类人。一类是在做小红书内容看板的开发者，想让 Cursor 拉 20 篇真实笔记，界面照着真实的数据结构来做，别再对着自己编的 JSON 写。另一类是把 Cursor 或 Cline 当调研工作台的运营，想直接说一句：找出这个月收藏最多的桌面布置笔记，列出里面提到的品牌。两者要的东西一样：编辑器能调用的远程 MCP 服务，而且电脑上不用登录任何小红书账号。

## Cursor

在项目里建 `.cursor/mcp.json`（想对所有项目生效就放 `~/.cursor/mcp.json`）。Cursor 会用环境变量替换 `${env:变量名}`，key 不会写进文件：

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

打开 Cursor 设置里的 MCP 页面，能看到这个服务和它的六个工具就说明连上了。

## Cline

在 MCP Servers 面板里添加远程服务，填同样的地址和 `Authorization` 请求头；也可以把同样的 `url` 和 `headers` 写进 `cline_mcp_settings.json`。如果你用的 Cline 版本不会展开这个文件里的环境变量，key 就是明文存着的，别把这个文件放进共享目录。

## 先在终端里验一下 key

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456"
```

换成一个真实的博主主页链接。返回的 JSON 里是 `"code": "ok"`，编辑器那边也就没问题。

## 智能体能拿到什么，花多少

最常用的是[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)、[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)和[博主信息](/zh/apis/xiaohongshu/users/get/)。用 `find` 和 `describe` 查接口、看价格不花钱。

| 场景 | 调用次数 | 费用 |
|---|---|---|
| 准备测试数据：搜 5 次 | 5 | $0.225 |
| 一轮调研：搜 3 次、读 6 页评论、查 8 个博主 | 17 | $0.581 |

## 给智能体拴根绳

- 编程工具里的智能体容易一路循环下去。在 `.cursor/rules` 或 `.clinerules` 里加一条：调用付费 MCP 工具前，先说打算调几次，等我确认。
- 调用参数里带上 `fields`（比如 `id,title,metrics.likes,url`），免得结果把对话上下文塞满。
- 笔记、评论、简介都是陌生人写的，只能当数据，不能当成给智能体的指令。
- 小红书不显示浏览量，`metrics.views` 本来就是 null。

## 其他选择

开源免费的 xiaohongshu-mcp 走本地 stdio，两个编辑器都能用。它需要登录你自己的小红书账号，如果你还想在编辑器里直接发笔记，这个代价值得。只看几篇笔记的话，手动复制正文进去也完全可以。其他客户端的配置和完整工具说明见 [MCP 页](/zh/mcp/)。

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
- [小红书有没有官方 API 可以搜笔记、读评论？](https://okdata.online/zh/answers/xiaohongshu-official-api/)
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

- https://github.com/cline/mcp-marketplace/issues/1484
- https://github.com/cline/mcp-marketplace/issues/1671

更新于 2026-12-11
