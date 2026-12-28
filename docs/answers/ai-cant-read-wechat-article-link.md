Canonical page: https://okdata.online/answers/ai-cant-read-wechat-article-link/

# Why do Jina Reader and other web readers fail on WeChat article links?

> Jina Reader, crawlers and LangChain loaders often get WeChat's verification page instead of the article. Route WeChat links to an article API instead: cost, code, limits.

**Short answer: **WeChat answers most automated fetches of mp.weixin.qq.com with a verification page (环境异常) instead of the article, so generic readers hand your AI pipeline captcha text or nothing at all. Send WeChat links to a dedicated article endpoint and keep your reader for every other site: okdata returns the full text, account and publish time for $0.022 per link.

Picture a research agent that reads the 40 links your team drops into a channel each day and writes a morning brief. Most links go through Jina Reader or a crawler and come back as clean Markdown. The WeChat ones come back as a few lines asking you to verify your environment, and the agent either says it could not read them or, worse, summarises the verification page and embeds it into your knowledge base. The Jina Reader tracker has several reports of exactly this. The fix is small: route links on mp.weixin.qq.com to [Official Account article detail](/apis/wechat_mp/articles/get/) and leave every other site to the reader you already use.

## Route by host

```python
import os
import requests
from urllib.parse import urlparse

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BLOCK_SIGNS = ("环境异常", "完成验证")

def read_wechat(url):
    body = requests.get(API + "/v1/wechat_mp/get/article", headers=H,
                        params={"url": url}, timeout=60).json()
    if body["code"] != "ok":
        return {"url": url, "error": body["code"], "retry": body["retry"]}
    a = body["data"]["item"]
    return {"url": url, "title": a["title"], "text": a["text"],
            "account": a["author"]["name"], "published_at": a["published_at"]}

def read_other(url):
    text = requests.get("https://r.jina.ai/" + url, timeout=60).text
    if any(sign in text[:500] for sign in BLOCK_SIGNS):
        return {"url": url, "error": "blocked_page"}
    return {"url": url, "text": text}

def read_url(url):
    host = urlparse(url).hostname or ""
    return read_wechat(url) if host == "mp.weixin.qq.com" else read_other(url)
```

The check on the first 500 characters matters even after you route WeChat away. Other sites also answer bots with challenge pages, and a pipeline that stores them silently fills a vector store with noise.

## What it costs

| Volume | Calls | Cost |
|---|---|---|
| One article | 1 | $0.022 |
| 20 WeChat links a day for 30 days | 600 | $13.20 |
| Backfilling 2,000 saved links | 2,000 | $44.00 |

A deleted article in the list returns `not_found` and is still charged as one call, so budget for every link you send.

## Limits worth knowing

- The body comes back as plain text. Images, charts and image captions are not included; if a post is mostly infographics, the text will be thin.
- Articles removed by the author or by WeChat return `not_found`. Do not retry those.
- Article detail returns the text, not the numbers: reads and likes are null there and the response says why. [Article stats](/apis/wechat_mp/articles/metrics/) takes the same link and returns reads, likes, 在看, shares, saves and comments for $0.045.
- For an account's whole back catalogue rather than single links, list it first with [Official Account article history](/apis/wechat_mp/accounts/articles/list/).
- Only public articles. The text belongs to its author: summarise and cite, do not republish.

## Other ways to handle it

For a single article, copying the text into the chat is free and works every time. A headless browser on a residential connection gets through sometimes, but you inherit the upkeep when WeChat changes its checks. WeChat's official API returns articles only for accounts you own, which is the right choice for your own back catalogue. For following whole accounts, an RSS bridge such as wewe-rss is free if you can keep its WeChat Reading login alive. The [content research page](/solutions/content-research/) shows how this fits with the other platforms.

## Endpoints used

- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How many fewer reads do the second and later articles in a WeChat push get?](https://okdata.online/answers/wechat-headline-vs-secondary-article-reads/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/jina-ai/reader/issues/1187
- https://github.com/jina-ai/reader/issues/1183
- https://github.com/openai/codex/issues/34118

Updated 2026-11-12
