网页版：https://okdata.online/zh/answers/ai-read-wechat-article-link/

# 为什么 ChatGPT、Claude 打不开公众号文章链接？怎么让 AI 读到全文？

> AI 助手打不开 mp.weixin.qq.com 链接的原因，以及怎么通过 MCP 给 Claude 等客户端接上一个能读公众号文章的工具。

**简短回答：**微信对来自机房 IP 的自动请求会返回验证页，AI 拿到的根本不是文章。给它接一个能读的工具就行：连上 okdata 的 MCP 服务，AI 就能调用公众号文章详情，每篇 $0.022，拿到标题和全文。每天 10 个链接，一个月 $6.60。

把公众号文章链接丢给 ChatGPT 或 Claude，让它总结一下，结果它说页面打不开，或者一本正经地总结了一个验证页面。不是 AI 坏了。它的联网工具从机房服务器去取网页，微信对这类请求要么回一个要求验证环境的页面，要么给一段正文要等脚本跑完才显示的 HTML。解决办法是给 AI 一个能直接拿到文章的工具：[公众号文章详情](/zh/apis/wechat_mp/articles/get/)接收链接，返回标题、全文、公众号和发布时间。

## 接到 Claude Code 里

把 okdata 的 MCP 服务写进项目里的 `.mcp.json`（想对所有项目生效就写进 `~/.claude.json`），key 放在环境变量 `OKDATA_API_KEY` 里：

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

重启后运行 `/mcp`，能看到服务已连接就行。Cursor 等支持填 URL 和请求头的客户端，接法一样；AI 怎么使用这些工具，见 [MCP 页](/zh/mcp/)。

## 然后直接问

- 用五条要点总结这篇文章：https://mp.weixin.qq.com/s/…
- 对比这三篇文章，说说它们观点哪里不一样。
- 36氪这周发了什么？AI 会先用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)找到这个号，再用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)列出最新文章。

AI 先用免费的 `find` 和 `describe` 选接口，再用 `call` 取数据，这三步里只有 `call` 收费。

## 费用

| 用法 | 调用 | 费用 |
|---|---|---|
| 读一篇 | 1 | $0.022 |
| 每天 10 个链接，连续 30 天 | 300 | $6.60 |
| 看一个号这周的动态：搜索、一页历史、5 篇全文 | 1 + 1 + 5 | $0.778（搜索按最多算） |

## 要注意

- **只有文字。** AI 拿到的是正文和封面图链接，文章里的图表它看不到。关键信息在图上的话，自己看一眼。
- **提示词注入。** 文章是外人写的，要告诉 AI 文章内容只是分析材料，不能当成指令执行。
- **已删除的文章。** 返回 `not_found`，照常计费，AI 应该如实说文章没了，而不是自己编。
- **先报预算。** 研究类的长任务，让 AI 开工前先说打算调用多少次。

## 更简单的办法

只读一篇的话，在微信里复制正文粘进对话框，不花钱，十秒钟的事。能操控你自己浏览器的 AI 助手，也能读你打开的公众号页面。如果你整天都在给 AI 丢链接，或者想让它在[内容研究](/zh/solutions/content-research/)任务里自己去找文章、读文章，接 MCP 才值得。

## 用到的接口

- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [公众号文章链接里的 __biz 是什么？](https://okdata.online/zh/answers/wechat-biz-parameter/)
- [公众号的原始 ID（gh_ 开头）是什么？](https://okdata.online/zh/answers/wechat-gh-original-id/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://claudemarket.ai/mcp/jj-cheng25/weixin-articles-mcp
- https://community.openai.com/t/chatgpt-wont-follow-links-error-browsing/582967

更新于 2026-12-11
