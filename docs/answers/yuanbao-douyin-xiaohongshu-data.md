Canonical page: https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/

# Can Tencent Yuanbao read Douyin and Xiaohongshu data?

> Yuanbao's search is built on WeChat Official Accounts and Channels, it has no documented MCP or plugin slot, and Yuanqi has shut down. What works instead, with costs.

**Short answer: **Not directly. Tencent describes Yuanbao's web search as drawing on WeChat Official Accounts, Channels and other Tencent sources, with no mention of Douyin or Xiaohongshu, and we found no documented way to add an MCP server or plugin to a Yuanbao chat. What works: add okdata as a custom MCP connector in Tencent Cloud's WorkBuddy, or pull the data through the API and paste it into Yuanbao. Douyin search is $0.022 a page and Xiaohongshu search $0.045; a two-platform comment digest costs about $0.759.

A small freeze-dried coffee brand writes its copy in Yuanbao every day. Before Monday's meeting the boss wants to know what people on Douyin and Xiaohongshu said about freeze-dried coffee this week, and what they complained about most. Whether Yuanbao can answer depends on whether it can reach those two platforms.

## The short answer

| What you want from Yuanbao | Where it stands |
|---|---|
| Search inside Douyin and Xiaohongshu | Tencent's app listing says Yuanbao searches "WeChat Official Accounts, Channels and other Tencent sources"; Douyin and Xiaohongshu are not mentioned |
| Read a Douyin or Xiaohongshu share link | Tencent publishes nothing on this, so we make no claim |
| Connect your own data source (MCP, plugin) | We found no documented way in Yuanbao chat |
| Build an agent with plugins in Tencent Yuanqi | Yuanqi shut down on 9 November 2026 |

Checked against Tencent's own pages in November 2026. Two things are easy to mix up. Yuanbao's group feature can host an OpenClaw bot, and Yuanbao's official FAQ says you can tell it to find and add skills; we have not tested that route. Tencent Cloud's "Yuanbao Search MCP" is a web search tool for other AIs: per its page it returns page titles, summaries, URLs, dates and sites, not the likes and comments of individual posts.

## What works

**WorkBuddy, Tencent Cloud's work assistant.** Tencent's docs say it takes custom MCP connectors. Add `https://api.okdata.online/mcp` with an `Authorization: Bearer okd_...` header and it can search both platforms, read comments and write the summary. Steps are on the [WorkBuddy page](/integrations/workbuddy/). WorkBuddy's own credits for summarising are billed separately from okdata.

**The API, then Yuanbao.** Pull the data with a script and paste the text into Yuanbao:

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def first_page(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

posts = first_page("/v1/xiaohongshu/search/notes", query="冻干咖啡", sort="popular",
                   fields="id,url,title,metrics.likes")
for p in posts[:5]:
    print(p["title"], p["metrics"]["likes"], p["url"])
    for c in first_page("/v1/xiaohongshu/list/note_comments", id=p["id"], fields="text,likes"):
        print("  -", c["text"])
```

**ADP, for bots in WeChat or WeCom.** Tencent's replacement for Yuanqi, the Agent Development Platform, accepts MCP tools over streamableHttp with custom headers. Its publishing channels (Official Accounts, WeChat customer service, mini programs, WeCom, DingTalk, Feishu) do not include Yuanbao. Other clients are on the [integrations page](/integrations/).

## A weekly digest, priced

| Step | Calls | Cost |
|---|---|---|
| [Douyin video search](/apis/douyin/videos/search/), most liked, 2 pages | 2 | $0.044 |
| [Xiaohongshu note search](/apis/xiaohongshu/notes/search/), popular, 2 pages | 2 | $0.09 |
| Comments on 5 Douyin videos, 2 pages each | 10 | $0.025 |
| Comments on 5 Xiaohongshu notes, 2 pages each | 10 | $0.60 |
| Total | 24 | $0.759 |

One share link costs $0.0025 on [Douyin video detail](/apis/douyin/videos/get/) or $0.045 on [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/). A call that reached the platform is charged even if it comes back empty or fails; calls stopped earlier (bad parameters, low balance) are free, as are find, describe, read_more and account over MCP. New accounts usually get $0.20 of trial credit.

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [How do I use an LLM to find customer pain points in Douyin and Xiaohongshu comments?](https://okdata.online/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-11-17): 

- https://apps.apple.com/cn/app/id6480446430
- https://yuanqi.tencent.com/cl/service-discontinuation
- https://yuanqi.tencent.com/cl/adp-guide
- https://cloud.tencent.com/document/product/1831/134525
- https://cloud.tencent.com/document/product/1759/117855
- https://cloud.tencent.com/developer/mcp/server/11764
- https://cloud.tencent.com/developer/news/3745346

Updated 2026-11-16
