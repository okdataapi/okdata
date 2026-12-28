网页版：https://okdata.online/zh/answers/wechat-official-account-mcp-server/

# 有没有能让 AI 读公众号文章的 MCP？

> 让 Claude、Cursor 等 MCP 智能体搜公众号、翻历史文章、读全文，不用微信登录、不用扫码。配置写法和费用。

**简短回答：**有。okdata 的 MCP 服务给智能体提供公众号搜索、历史文章和文章全文，和其他平台的接口放在一起，不用扫码登录。读一篇文章 $0.022；翻一页历史文章（约 10 篇标题）$0.028；搜公众号按返回的账号数计费，每个 $0.064。

一位做战略的同事每周一都会问 Claude：36氪、虎嗅、晚点上周发了哪些讲 AI 硬件的文章？每个号列三条要点，附链接。Claude 自己打不开公众号文章，微信对大多数自动访问只回一个验证页面。手里已经有链接时，单篇文章阅读工具能帮上忙，可这个问题是从公众号名字开始的。okdata 的 MCP 服务把整条路都覆盖了：找到公众号，列出它发了什么，再读真正相关的那几篇。

## 智能体的三步

1. **找公众号**：用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)，返回每个号的原始 ID（gh_ 开头）。这一步按返回的账号数计费，一次最多 $0.64，所以要让智能体按准确的号名搜；更省的办法是直接把 gh_ ID 或微信号告诉它，跳过搜索。
2. **列历史文章**：用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)，每次约 10 篇，从新到旧，带标题、链接和发布时间。多数时候看标题就能决定读哪篇。
3. **读全文**：用[公众号文章详情](/zh/apis/wechat_mp/articles/get/)，返回纯文本正文，以及所属公众号和发布时间。

## 配置

Claude Code 读取 `.mcp.json`；其他客户端见 [MCP 页](/zh/mcp/)。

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

想在智能体之外先测一下，可以按原始 ID 列出一个号最近的文章：

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/list/account_articles" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=gh_363b924965e9"
```

## 周一简报的账

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 3 个号的历史文章，各 1 页 | 3 | $0.084 |
| 相关的 12 篇读全文 | 12 | $0.264 |
| 每周合计 | 15 | $0.348 |
| 只知道号名时的一次性搜索 | 搜 3 次 | 最多 $1.92 |

## 限制

- 正文以纯文本返回，文章里的图片和图表不包含在内。
- 文章列表里一般不带阅读数和点赞数，返回 null，原因写在 `meta.unavailable` 里。要这些数字，Agent 会逐篇调[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)，每篇 $0.045。
- 已删除或被处理的文章返回 `not_found`，这次调用照常计费。
- 只读公开文章，不会读取你自己微信里的任何内容。

## 其他做法

只是想让 AI 读一篇别人发来的文章，直接把正文粘进对话就行，免费，哪个模型都能用。wewe-rss 这类免费自建工具能把公众号变成 RSS，支持 RSS 的智能体都能读，不过它依赖微信读书的登录，隔一阵要重新续。如果是你自己的公众号，微信官方接口就能直接取已发布的文章。长期盯一批公众号的做法见[竞品监控方案](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/Wechat-ggGitHub/Awesome-GitHub-Repo/issues/409
- https://github.com/521xueweihan/HelloGitHub/issues/4218

更新于 2026-11-12
