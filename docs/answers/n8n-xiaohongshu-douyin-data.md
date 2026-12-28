Canonical page: https://okdata.online/answers/n8n-xiaohongshu-douyin-data/

# Where does an n8n workflow get Xiaohongshu or Douyin data from?

> n8n has no Xiaohongshu or Douyin node. Feed workflows from an HTTP Request node, or the MCP Client tool in an AI Agent, against one social data API, no cookies. Costs.

**Short answer: **From an HTTP Request node pointed at a social data API, or from the MCP Client tool inside an AI Agent node, because n8n has no built-in Xiaohongshu or Douyin node. With okdata the node sends your key as a Bearer header and gets JSON back: a Xiaohongshu search costs $0.045, a Douyin search $0.022 and a page of Douyin comments $0.0025.

A content team runs one n8n workflow every Monday: search five keywords on Xiaohongshu and three on Douyin, keep the top notes and videos, write them to a Feishu sheet, and have an AI node suggest angles for the week. Everything after the first step has an n8n node. The first step does not, which is why people end up wiring in a self-hosted Xiaohongshu MCP with a logged-in browser and then chasing timeouts. A plain HTTP call is enough.

## Two ways in

**HTTP Request node** (for fixed workflows), here with [Xiaohongshu note search](/apis/xiaohongshu/notes/search/), [Douyin video search](/apis/douyin/videos/search/) and [Douyin video comments](/apis/douyin/videos/comments/list/):

- Method `GET`, URL `https://api.okdata.online/v1/xiaohongshu/search/notes`, or `https://api.okdata.online/v1/douyin/search/videos` for Douyin.
- Authentication: Generic Credential Type, Header Auth, with name `Authorization` and value `Bearer okd_...`.
- Query parameters: `query`, `sort` (`latest` or `popular` on Xiaohongshu), and `fields` to keep the output small.
- The items are in `data.items`; split them with an Item Lists or Split Out node.

**MCP Client tool** (for AI Agent nodes): point it at `https://api.okdata.online/mcp` with the same header. The agent then gets `find`, `describe`, `call`, `read_more` and `account` for every endpoint and decides what to fetch. Good for open questions, less predictable in cost.

Full screen-by-screen setup is on the [integrations page](/integrations/).

## Paging without surprises

The HTTP Request node has built-in pagination. Choose "Update a Parameter in Each Request", set the query parameter `cursor` to `{{ $response.body.page.next_cursor }}`, set "Pagination Complete When" to the expression `{{ !$response.body.page.has_more }}`, and turn on "Limit Pages Fetched". Each page is a separate paid call, so the limit is your budget.

## What the Monday workflow costs

| Step | Calls | Cost |
|---|---|---|
| 5 Xiaohongshu keywords × 2 pages | 10 | $0.45 |
| 3 Douyin keywords × 2 pages | 6 | $0.132 |
| 2 pages of comments on 5 Douyin videos | 10 | $0.025 |
| Weekly total | 26 | $0.607 |
| A year of Mondays | 1,352 | $31.564 |

## Test the call before building the node

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营 装备" \
  -d sort=popular \
  -d fields=id,url,title,metrics.likes,author.name
```

If this returns notes, the same settings work in the node.

## Gotchas

- Errors come back as JSON with `code`, `message` and `retry`. In the node's options, turn on "Never Error" and route on `code` with an IF node, so one failed keyword does not stop the run. A call with bad parameters is free, but a failed answer that reached the platform is charged like any call.
- Xiaohongshu does not show view counts; `metrics.views` is null.
- Douyin comments need the video `id` from the search result, not the share link.
- Only public data. Nothing in this setup can post or comment as your account.

## Other routes

The open-source xiaohongshu-mcp works with n8n for free and can also publish notes, which the API cannot do. It runs a browser logged into your account, and its issue tracker has a long list of n8n connection errors and request timeouts, so it suits a machine you can watch. Community templates for other paid APIs exist too; pick by price and coverage. For n8n and the other workflow tools, see [integrations](/integrations/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I use an LLM to find customer pain points in Douyin and Xiaohongshu comments?](https://okdata.online/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/253
- https://github.com/xpzouying/xiaohongshu-mcp/issues/186

Updated 2026-11-12
