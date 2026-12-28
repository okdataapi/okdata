网页版：https://okdata.online/zh/answers/ai-cant-read-wechat-article-link/

# Jina Reader 这类网页读取工具为什么读不了公众号文章？AI 流程里该怎么换？

> Jina Reader、爬虫和 LangChain 加载器读公众号链接，经常只拿到「环境异常」验证页。把公众号链接单独交给文章接口：费用、代码和限制。

**简短回答：**微信对 mp.weixin.qq.com 的自动化访问，大多只回一个「环境异常」验证页，文章本身拿不到，所以通用的网页读取工具交给 AI 流程的要么是验证页文字，要么什么都没有。把公众号链接单独交给文章接口，其他网站继续用原来的读取工具：okdata 按链接返回全文、公众号名和发布时间，每篇 $0.022。

设想一个调研智能体：团队每天往群里丢 40 个链接，它每天早上读完写一份简报。大部分链接走 Jina Reader 或自建爬虫，回来的是干净的 Markdown；公众号文章回来的却只有几行字，让你「完成验证」。智能体要么说读不了，要么更糟，把验证页当正文总结了，还顺手存进了知识库。Jina Reader 的 issue 里有好几条一模一样的反馈。解决办法很小：mp.weixin.qq.com 的链接改走[公众号文章详情](/zh/apis/wechat_mp/articles/get/)，其他网站照旧用你现在的读取工具。

## 按域名分流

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

就算公众号已经分流出去，检查前 500 个字符这一步也值得留着。别的网站同样会给机器人返回验证页，流程不检查就入库，向量库里会悄悄混进一堆噪音。

## 费用

| 量级 | 调用次数 | 费用 |
|---|---|---|
| 一篇文章 | 1 | $0.022 |
| 每天 20 个公众号链接，跑 30 天 | 600 | $13.20 |
| 一次性补读 2,000 个收藏链接 | 2,000 | $44.00 |

列表里混着已删除的文章的话，它们返回 `not_found`，每篇也照常计费，按链接总数做预算就行。

## 需要知道的限制

- 正文是纯文本，不含图片、图表和图注。如果一篇文章主要靠长图表达，拿到的文字会很少。
- 被作者删除或被平台处理的文章返回 `not_found`，这类不要重试。
- 文章详情只给正文，不给数字：阅读数、点赞数为空，返回里会写明原因。要这些数字，用[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)传同一个链接，返回阅读、点赞、在看、分享、收藏和评论数，每篇 $0.045。
- 想要一个号的全部历史文章，先用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)列出来。
- 只能读公开文章。内容版权归作者，可以总结、引用，不要整篇转载。

## 其他办法

只读一两篇的话，把正文复制进对话框最省事，也最稳。在家用宽带上跑无头浏览器有时能过验证，但微信一改规则就得跟着修。微信官方接口只能取你自己公众号的文章，整理自家历史内容时它是正解。要长期跟踪整个号，wewe-rss 这类 RSS 方案免费，前提是你能一直维持它的微信读书登录。和其他平台怎么配合，见[内容调研方案](/zh/solutions/content-research/)。

## 用到的接口

- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [公众号次条、第三条以后的文章，阅读比头条少多少？（2026 实测）](https://okdata.online/zh/answers/wechat-headline-vs-secondary-article-reads/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/jina-ai/reader/issues/1187
- https://github.com/jina-ai/reader/issues/1183
- https://github.com/openai/codex/issues/34118

更新于 2026-11-12
