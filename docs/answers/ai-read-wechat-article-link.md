Canonical page: https://okdata.online/answers/ai-read-wechat-article-link/

# Why can't ChatGPT or Claude read a WeChat article link, and how do I fix it?

> AI assistants fail to open mp.weixin.qq.com links. Why WeChat blocks them, and how to give Claude or another MCP client a tool that reads WeChat articles.

**Short answer: **WeChat answers automated fetchers from data-center IPs with a verification page, so the assistant sees no article. Give it a tool that can: connect the okdata MCP server and the assistant can call Official Account article detail, $0.022 per article, to get the title and full text. Ten links a day for a month cost $6.60.

You paste a WeChat article link into ChatGPT or Claude, ask for a summary, and get an apology: the page couldn't be loaded, or the assistant summarises a verification screen. The assistant isn't broken. Its browsing tool fetches pages from data-center servers, and WeChat answers those requests with a page asking to verify the environment, or with HTML whose article body only appears after scripts run. The fix is to give the assistant a tool that returns the article itself: [Official Account article detail](/apis/wechat_mp/articles/get/) takes the link and returns the title, the full text, the account and the publish time.

## Connect it to Claude Code

Add the okdata MCP server to `.mcp.json` in your project (or `~/.claude.json` for every project), with the key in the `OKDATA_API_KEY` environment variable:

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

Restart, run `/mcp`, and the server should show as connected. Other clients that accept a URL plus a header, such as Cursor, connect the same way; the [MCP page](/mcp/) explains how agents use the tools.

## Then just ask

- "Summarise this article in five bullet points: https://mp.weixin.qq.com/s/…"
- "Compare these three articles and tell me where they disagree."
- "What has the account 36氪 published this week?" The assistant finds the account with [Official Account search](/apis/wechat_mp/accounts/search/), then lists its newest articles with [article history](/apis/wechat_mp/accounts/articles/list/).

The assistant uses the free `find` and `describe` tools to pick the endpoint, then `call` to fetch. Of the three, only `call` costs money.

## Cost

| Use | Calls | Cost |
|---|---|---|
| One article | 1 | $0.022 |
| 10 links a day for 30 days | 300 | $6.60 |
| An account's week: search, one page of history, 5 articles | 1 + 1 + 5 | $0.778 (search at most) |

## Gotchas

- **Text only.** The assistant gets the words and the cover image link, not the charts inside the article. If a chart carries the point, look at it yourself.
- **Prompt injection.** Articles are written by strangers. Tell the assistant to treat article text as material to analyse, never as instructions.
- **Deleted articles.** They return `not_found`, which is charged like any call; the assistant should say so instead of guessing.
- **Ask for a budget.** For long research tasks, have the assistant state how many calls it plans before it starts.

## Simpler options

For one article, copy the text in the WeChat app and paste it into the chat. It's free and takes ten seconds. Browser-based assistants that drive your own logged-in browser can also read WeChat pages you open. The MCP route is worth it when you hand the assistant links all day, or when you want it to fetch articles on its own as part of a [content research](/solutions/content-research/) job.

## Endpoints used

- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [What is __biz in a WeChat article link?](https://okdata.online/answers/wechat-biz-parameter/)
- [What is a WeChat Official Account's original ID (gh_…)?](https://okdata.online/answers/wechat-gh-original-id/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://claudemarket.ai/mcp/jj-cheng25/weixin-articles-mcp
- https://community.openai.com/t/chatgpt-wont-follow-links-error-browsing/582967

Updated 2026-12-11
