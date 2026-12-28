Canonical page: https://okdata.online/answers/langchain-mcp-social-data-tools/

# How do I give a LangChain or LangGraph agent social media data tools?

> Add Douyin, Xiaohongshu, X and other social data to a LangChain or LangGraph agent, as a hand-written tool or through langchain-mcp-adapters. Code, costs, limits.

**Short answer: **Either wrap the endpoints you need as LangChain tools that call okdata over HTTP, or load the okdata MCP server with langchain-mcp-adapters and get the find, describe, call, read_more and account tools for all 1408 endpoints at once. Only data calls are billed, for example $0.045 per Xiaohongshu search page and $0.006 per X search page.

Pick the shape by how open the task is. A fixed pipeline, say "every morning, search Xiaohongshu for our three product names and summarize the new notes", is best served by one or two hand-written tools: small prompts, predictable calls, nothing for the model to explore. An open research agent that might need Douyin today and X tomorrow is better off with the MCP server, which lets it discover endpoints and prices by itself.

## Option 1: a hand-written tool

```python
import os, requests
from langchain_core.tools import tool

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

@tool
def search_xiaohongshu(query: str, sort: str = "general") -> list[dict]:
    """Search public Xiaohongshu notes. sort is general, latest or popular.
    One call returns about 20 notes and is billed once."""
    body = requests.get(API + "/v1/xiaohongshu/search/notes", headers=H, timeout=60,
                        params={"query": query, "sort": sort,
                                "fields": "id,url,title,text,metrics.likes,author.name"}).json()
    if body["code"] != "ok":
        # give the model the error so it can fix a parameter or stop
        return [{"error": body["code"], "message": body["message"], "retry": body["retry"]}]
    return body["data"]["items"]
```

Return errors as data rather than raising. The `retry` field tells the model whether trying again makes sense. A call with bad parameters is refused before it costs anything, so the model can fix the parameter and try again; a failed answer that reached the platform is charged. The endpoint behind it is [Xiaohongshu note search](/apis/xiaohongshu/notes/search/); [Douyin video search](/apis/douyin/videos/search/) and [X post search](/apis/x/posts/search/) work the same way with their own paths.

## Option 2: the MCP server through langchain-mcp-adapters

```python
import os
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "okdata": {
        "transport": "streamable_http",
        "url": "https://api.okdata.online/mcp",
        "headers": {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    }
})
tools = await client.get_tools()  # find, describe, call, read_more, account
```

Pass `tools` to `create_agent` or a LangGraph `ToolNode` like any other tools. `find` and `describe` are free, so the agent can read the price of an endpoint before it calls it.

## What a research run costs

| Run | Calls | Cost |
|---|---|---|
| 3 Xiaohongshu searches | 3 | $0.135 |
| 3 Douyin searches | 3 | $0.066 |
| 5 pages of X search | 5 | $0.03 |
| One mixed run with all of the above | 11 | $0.231 |

## Things to set before it runs unattended

- **A step limit.** LangGraph's `recursion_limit` (or `max_iterations` on older agents) is your cheapest guard against a loop that keeps paging.
- **Small results.** Ask for `fields` so each tool result stays a few kilobytes; see [view and fields](/docs/requests/).
- **Untrusted text.** Captions, notes and comments come from strangers. Tell the model they are data, and keep tools that send messages or spend money behind a human check.
- **Safe retries.** Over HTTP, send an `Idempotency-Key`; over MCP, pass `idempotency_key` to `call`. A repeat within 24 hours returns the stored result for free.

## Alternatives

LangChain's community loaders, such as the YouTube loader, are free and fine on a laptop, but many depend on scraping libraries that break or get blocked on cloud IPs. Official platform APIs are the right choice where they exist and cover your use, as with the YouTube Data API for search metadata. For Douyin and Xiaohongshu, there is no official public data API to fall back on. Client setups for other frameworks are on the [MCP page](/mcp/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [What should a social media monitoring job cost per month?](https://okdata.online/answers/social-listening-monthly-budget/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/langchain-ai/langchain-mcp-adapters/issues/460
- https://github.com/langchain-ai/langchain-mcp-adapters/pull/490

Updated 2026-11-12
