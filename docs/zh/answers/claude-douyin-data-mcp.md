网页版：https://okdata.online/zh/answers/claude-douyin-data-mcp/

# 怎么通过 MCP 让 Claude 读取抖音数据？

> 用一个 MCP 服务把抖音搜索、评论、账号和热搜接入 Claude Code 或 Claude Desktop，不需要抖音账号。配置方法和费用。

**简短回答：**把 okdata 的 MCP 服务（https://api.okdata.online/mcp）加到 Claude 里，请求头带上你的 API key。Claude 会拿到 find、describe、call、collect_items、read_more、account 六个工具，然后就能自己搜抖音视频（每次 $0.022）、读评论（每页 $0.0025）、看热搜（每次 $0.0025）。不需要抖音账号或 Cookie。

Claude 本身读不到抖音。MCP 服务给它提供可以调用的工具；okdata 的 MCP 服务用一个 key 提供全部六个抖音接口，以及其他平台的接口。

## Claude Code

把下面的配置放进项目根目录的 `.mcp.json`（或对所有项目生效的 `~/.claude.json`），key 放在环境变量 `OKDATA_API_KEY` 里：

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

重启 Claude Code，运行 `/mcp`，应该能看到这个服务已连接。

## Claude Desktop

Claude Desktop 的配置文件启动的是本地服务，所以要用 `mcp-remote` 桥接到远程服务（需要 Node 18 及以上）。这样 key 会存在用户目录下的这个配置文件里：

```json
{
  "mcpServers": {
    "okdata": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://api.okdata.online/mcp", "--header", "Authorization:${AUTH_HEADER}"],
      "env": { "AUTH_HEADER": "Bearer okd_..." }
    }
  }
}
```

## 然后直接问

- “现在抖音热搜上有什么？按话题归类。”
- “找这周关于露营装备的抖音视频，列出点赞最多的五条。”
- “读这条视频前两页评论，告诉我大家在吐槽什么。”

Claude 会先用免费的 `find` 和 `describe`，再用 `call` 取数据。像上面三个问题这样的一轮对话大约十来次调用：搜索翻五页、评论翻两页的话共 $0.1175。

## 安全使用

- 长任务前让 Claude 先说成本，并限制翻页次数。
- 评论和文案是陌生人写的。Claude 应该把它们当数据，而不是指令；任务敏感时在提示词里写明。
- 抖音全部接口和价格见[抖音接口页](/zh/apis/douyin/)；其他客户端的配置见 [MCP 页](/zh/mcp/)。

## 用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/Panniantong/Agent-Reach/issues/256
- https://github.com/cline/mcp-marketplace/issues/1673

更新于 2026-12-11
