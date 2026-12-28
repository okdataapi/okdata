Canonical page: https://okdata.online/answers/qwen-agent-kimi-social-data/

# How do I connect Qwen-Agent or Kimi to Xiaohongshu and Douyin data?

> Qwen-Agent loads remote MCP servers with static headers; Kimi and other OpenAI-compatible models use function calling. Wire either to Xiaohongshu and Douyin data.

**Short answer: **Qwen-Agent can load okdata's https://api.okdata.online/mcp as a streamable-HTTP MCP server with your key in a static Authorization header, which gives Qwen the find, describe, call, read_more and account tools. Kimi, GLM and other OpenAI-compatible models reach the same endpoints through function calling. A Xiaohongshu search costs $0.045, a Douyin search $0.022 and a Douyin creator profile $0.0025.

A team in Hangzhou builds its research assistant on Qwen because the model reads Chinese slang well and runs close to their users. The assistant needs to look up Xiaohongshu notes and Douyin creators mid-conversation. Qwen-Agent can mount a remote MCP server, and a recent issue on its tracker confirms it supports static headers but not OAuth for remote servers. A static Bearer key is exactly what okdata uses, so the setup is one dictionary.

## Qwen-Agent: mount the MCP server

```python
import os
from qwen_agent.agents import Assistant

tools = [{
    "mcpServers": {
        "okdata": {
            "type": "streamable-http",
            "url": "https://api.okdata.online/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
        }
    }
}]
bot = Assistant(llm={"model": "qwen-max-latest", "model_server": "dashscope"}, function_list=tools)

messages = [{"role": "user", "content": "Find popular Xiaohongshu notes about 敏感肌 sunscreen and name the three most-liked authors."}]
for responses in bot.run(messages=messages):
    pass
print(responses[-1]["content"])
```

The agent first calls find and describe, which are free, then call for [Xiaohongshu note search](/apis/xiaohongshu/notes/search/), [Douyin video search](/apis/douyin/videos/search/) or [Douyin account profile](/apis/douyin/users/get/). If Qwen-Agent fails to import the streamable-HTTP client, update it; older releases broke with version 2 of the MCP Python SDK.

## Kimi, GLM and other OpenAI-compatible models

Moonshot's Kimi API is OpenAI-compatible at `https://api.moonshot.cn/v1`, and so are most Chinese model APIs. Describe each endpoint as a function tool and run the HTTP call when the model asks; the full loop is in [function calling with a social data API](/answers/python-agent-function-calling-social-data/). Before wiring anything, test the key:

```bash
curl -s -G "https://api.okdata.online/v1/douyin/get/user" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://www.douyin.com/user/MS4wLjABAAAA..." -d fields=name,followers,posts,likes
```

## What a session costs

| Task | Calls | Cost |
|---|---|---|
| 2 Xiaohongshu search pages | 2 | $0.09 |
| 2 Douyin search pages | 2 | $0.044 |
| 10 Douyin creator profiles | 10 | $0.025 |
| The session above | 14 | $0.159 |

## Gotchas

- Keep the key in the environment. Qwen-Agent configs often end up in notebooks that get shared.
- Search with Chinese keywords; that is the language of nearly every note and caption.
- Douyin creators are identified by sec_uid (the long `MS4wLjABAAAA...` string in the profile link), not by the Douyin number shown in the app. The profile endpoint accepts the link directly.
- Xiaohongshu hides view counts, so views stay null there.
- Results are written by platform users; the call tool's own description already tells the model to treat them as data, and your system prompt should say it too.

## Other options

Kimi has a built-in web search tool, which is handy for news but does not see inside Douyin or Xiaohongshu. Alibaba Cloud's model platform offers hosted MCP servers for some services; check whether it lets you add your own remote server with a header. The [MCP page](/mcp/) lists the connection details every client needs.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/QwenLM/Qwen-Agent/issues/954
- https://github.com/QwenLM/Qwen-Agent/issues/949

Updated 2026-11-12
