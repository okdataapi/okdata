Canonical page: https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/

# Is there a Xiaohongshu MCP server that doesn't need a QR code login?

> Read Xiaohongshu notes, comments and creator profiles from Claude, Cursor or any MCP agent without scanning a QR code or keeping a cookie alive. Setup, costs, limits.

**Short answer: **Yes. The okdata MCP server reads public Xiaohongshu data with an API key and no Xiaohongshu account, so there is no QR code to scan and no session that expires overnight. A note search costs $0.045 for about 20 notes, a full note $0.045 and a page of comments $0.045.

Yes, if your agent only needs to read. The open-source Xiaohongshu MCP servers drive a real browser that is logged into your own account, so the agent stops whenever that session ends: after a restart, after a device check, or simply after a few days. A research job that runs at 3 a.m. has nobody to scan the code. The okdata MCP server works on an API key instead. Your agent asks for data, we read the public pages, and nothing is tied to a Xiaohongshu account of yours.

## What the agent can read

- [Xiaohongshu note search](/apis/xiaohongshu/notes/search/): notes for a keyword, sorted by relevance, newest or most popular, filtered to video or image notes.
- [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/): the full text, every image or the video, likes, saves and comment count. It takes a note ID or a link, including xhslink.com share links.
- [Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/): comments with likes and reply counts, about 10 per page.
- [Creator profiles](/apis/xiaohongshu/users/get/), a creator's notes and the hot topics list are on the [Xiaohongshu API page](/apis/xiaohongshu/).

It cannot post, comment, like or open your drafts and messages. Anything that acts as you needs your login.

## What a session costs

The `find` and `describe` tools are free. Only `call` and `collect_items` are billed, at the price `describe` shows, and an empty or failed answer that reached the platform costs the same.

| Task | Calls | Cost |
|---|---|---|
| One keyword, 3 pages of results (about 60 notes) | 3 | $0.135 |
| Read 10 of those notes in full | 10 | $0.45 |
| Two pages of comments on 5 notes | 10 | $0.45 |
| All of the above | 23 | $1.035 |

## Connect it

For Claude Code, put this in `.mcp.json` and keep the key in the `OKDATA_API_KEY` environment variable. Cursor, Cline, Claude Desktop and others are on the [MCP page](/mcp/).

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

To check the key before the agent uses it, run one search by hand:

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营装备" -d sort=latest
```

## Limits worth knowing

- Xiaohongshu does not show view counts, so `metrics.views` is null and `meta.unavailable` says why.
- Each page is a separate charge. Tell the agent how many pages it may read before it starts.
- Only public notes come back. A deleted or private note returns `not_found`, which is still charged as one call.

## When the open-source MCP is the better choice

xiaohongshu-mcp is free and can publish notes and reply to comments as you. If the agent has to act as your account, that is the right tool, and the QR login is part of the deal. If it only reads and has to run unattended, an API key is less work. For bulk crawls you control end to end, MediaCrawler is another free option that also logs in with your account. More reading-only use cases are on the [content research page](/solutions/content-research/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Does Xiaohongshu have an official API for searching notes and reading comments?](https://okdata.online/answers/xiaohongshu-official-api/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/632
- https://github.com/xpzouying/xiaohongshu-mcp/issues/880
- https://github.com/xpzouying/xiaohongshu-mcp/issues/799

Updated 2026-12-11
