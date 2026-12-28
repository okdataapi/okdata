Canonical page: https://okdata.online/answers/qwen-douyin-xiaohongshu-data/

# How do I get Douyin, Xiaohongshu and WeChat data into Qwen?

> The Qwen app documents no way to add your own data source. QwenWork's desktop app takes a custom MCP connector: add okdata once, then ask in plain words for Douyin, Xiaohongshu and WeChat data.

**Short answer: **Use the QwenWork desktop app. Under Extensions → Connectors → + Add, add okdata as a custom MCP server once, with its URL and your key; after that you ask in plain words, such as "what did our rivals post on Douyin this week and what are the comments saying", and it fetches the data. Alibaba's description of the Qwen app mentions no MCP or custom connectors and says nothing about reading Douyin or Xiaohongshu links. okdata is pay per call with no monthly fee: a page of a Douyin account's videos is $0.0025, a page of Xiaohongshu search $0.045, a page of an Official Account's articles $0.028. A weekly scan of three rivals across the three platforms is 30 calls, about $0.6825.

"Qwen" is several products now, and only one of them can take your own data source.

| Product | Douyin, Xiaohongshu and WeChat data |
|---|---|
| Qwen app | Its App Store description lists a work assistant, scheduled tasks, an agent square of official brand agents, food delivery and government services. Nothing about adding MCP or a custom connector, nothing about reading Douyin or Xiaohongshu links |
| QwenWork desktop | Yes: Extensions → Connectors takes a custom MCP server |
| QwenWork web | Alibaba documents the custom MCP steps for the desktop client only, and its FAQ says browser automation is client-only |
| Model Studio API | The Responses API takes MCP servers over SSE only; okdata serves Streamable HTTP, so use function calling instead |

Checked against Alibaba's pages in November 2026 (Qwen app 7.6.7 on the App Store).

## Connect once in QwenWork

Get a key in the [console](/console/); new accounts usually get $0.20 of trial credit. In QwenWork desktop open Extensions → Connectors → + Add → fill in by hand. Server type Streamable HTTP / SSE, name `okdata`, address `https://api.okdata.online/mcp`, and a header `Authorization: Bearer okd_…`. Turn it on under Installed → Custom and start a new task; Alibaba's FAQ says connector changes only apply in a new task. Ask for your okdata balance to confirm. Full steps are on the [QwenWork page](/integrations/qwenwork/).

From then on, just ask. A Douyin share link goes to [Douyin video details](/apis/douyin/videos/get/) ($0.0025) and then [comments](/apis/douyin/videos/comments/list/) ($0.0025 a page); a topic goes to [Douyin search](/apis/douyin/videos/search/) or [Xiaohongshu search](/apis/xiaohongshu/notes/search/); a Xiaohongshu link to [note details](/apis/xiaohongshu/notes/get/) ($0.045); an Official Account to its [article list](/apis/wechat_mp/accounts/articles/list/) and [full text](/apis/wechat_mp/articles/get/), with no QR login. Every endpoint has its own price; you pay per call.

## A weekly scan of three rivals

| Step | Calls | Cost |
|---|---|---|
| Douyin: newest page of each rival's [videos](/apis/douyin/users/videos/list/) | 3 | $0.0075 |
| Douyin: top 2 videos each, 2 comment pages | 12 | $0.03 |
| Xiaohongshu: search each brand name, newest first, 1 page | 3 | $0.135 |
| Xiaohongshu: top 2 notes each, 1 [comment](/apis/xiaohongshu/notes/comments/list/) page | 6 | $0.36 |
| Official Accounts: newest page of articles | 3 | $0.084 |
| Official Accounts: full text of the newest article | 3 | $0.066 |
| Weekly total | 30 | $0.6825 |

QwenWork's own points are a separate bill. QwenWork also has a built-in browser connector that drives your logged-in Chrome; it is fine for a link or two, but Alibaba notes it is slower than chat, takes over the tab, and leaves captchas and QR logins to you.

## Qwen app only: fetch, then upload

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{path}: {body['code']} {body['message']}")
    return body["data"]

notes = get("/v1/xiaohongshu/search/notes", query="BrandA cat food", sort="latest",
            fields="id,url,title,metrics.likes")["items"]
lines = []
for n in sorted(notes, key=lambda n: n["metrics"]["likes"] or 0, reverse=True)[:2]:
    lines.append(f"{n['title']} {n['url']}")
    lines += [f"  - {c['text']}" for c in get("/v1/xiaohongshu/list/note_comments", id=n["id"], fields="text")["items"]]
open("notes.txt", "w", encoding="utf-8").write("\n".join(lines))
```

Upload `notes.txt` to the Qwen app (its listing says it takes ten files at once) and ask what people complain about. Developers building on Qwen models: see [Qwen-Agent and Kimi](/answers/qwen-agent-kimi-social-data/). Other assistants: [Doubao](/answers/doubao-douyin-xiaohongshu-data/), [Yuanbao](/answers/yuanbao-douyin-xiaohongshu-data/), [WorkBuddy](/answers/workbuddy-douyin-xiaohongshu-wechat-data/).

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How do I connect Douyin, Xiaohongshu and WeChat data in WorkBuddy?](https://okdata.online/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)

## Sources

Where people asked this (read 2026-11-17): 

- https://help.aliyun.com/zh/qwenwork/desktop-connectors
- https://help.aliyun.com/zh/qwenwork/product-faq
- https://help.aliyun.com/zh/qwenwork/personal-benefits
- https://apps.apple.com/cn/app/id6466733523
- https://help.aliyun.com/zh/model-studio/mcp
- https://help.aliyun.com/zh/model-studio/qwen-function-calling

Updated 2026-11-17
