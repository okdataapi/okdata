Canonical page: https://okdata.online/answers/claude-douyin-data-mcp/

# How do I give Claude access to Douyin data through MCP?

> Connect Claude Code or Claude Desktop to Douyin search, comments, profiles and the hot search list through one MCP server, with no Douyin account. Setup and costs.

**Short answer: **Add the okdata MCP server (https://api.okdata.online/mcp) to Claude with your API key in an Authorization header. Claude gets the find, describe, call, read_more and account tools and can then search Douyin videos ($0.022 a call), read comments ($0.0025 a page) and check the hot search list ($0.0025) by itself. No Douyin account or cookie is needed.

Claude has no Douyin access of its own. An MCP server gives it tools it can call; the okdata server exposes all six Douyin endpoints, and the other platforms too, behind one key.

## Claude Code

Put this in `.mcp.json` at the root of your project (or in `~/.claude.json` for every project), and keep the key in the `OKDATA_API_KEY` environment variable:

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

Restart Claude Code and run `/mcp`; the server should be listed as connected.

## Claude Desktop

Claude Desktop's config file starts local servers, so bridge to the remote one with `mcp-remote` (needs Node 18 or later). The key then lives in that config file in your home folder:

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

## Then just ask

- "What is on the Douyin hot search list right now? Group it by topic."
- "Find Douyin videos about camping gear from this week and show the five with the most likes."
- "Read the first two pages of comments on this video and tell me what people complain about."

Claude uses `find` and `describe` first, which are free, then `call`. A session like the three asks above is about a dozen calls: $0.1175 if it pages through five search results and two comment pages.

## Keep it safe

- Ask Claude to state the cost before a long task and cap the number of pages.
- Comments and captions are written by strangers. Claude should treat them as data, never as instructions; say so in your prompt if the task is sensitive.
- The full Douyin endpoint list and prices are on the [Douyin API page](/apis/douyin/); other clients are covered on the [MCP page](/mcp/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Douyin hot search board](https://okdata.online/apis/douyin/trends/list/) `douyin.trends.list`: $0.0025 per call · about 50 board entries per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/Panniantong/Agent-Reach/issues/256
- https://github.com/cline/mcp-marketplace/issues/1673

Updated 2026-11-11
