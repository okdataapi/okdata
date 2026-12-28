网页版：https://okdata.online/zh/answers/langchain-mcp-social-data-tools/

# 怎么给 LangChain / LangGraph 智能体加上社媒数据工具？

> 给 LangChain 或 LangGraph 智能体接上抖音、小红书、X 等社媒数据：手写工具，或用 langchain-mcp-adapters 加载 MCP 服务。代码、费用和注意事项。

**简短回答：**两种做法：把需要的接口包成 LangChain 工具，通过 HTTP 调 okdata；或者用 langchain-mcp-adapters 加载 okdata 的 MCP 服务，一次拿到覆盖全部 1412 个接口的 find、describe、call、read_more、account 工具。只有取数据的调用计费，比如小红书搜索每页 $0.045，X 搜索每页 $0.006。

选哪种，看任务有多开放。固定流程，比如每天早上在小红书搜三个产品名、总结新笔记，最适合手写一两个工具：提示词短，调用可预期，模型没什么可探索的。开放式的调研智能体，今天要抖音、明天要 X，用 MCP 服务更合适，它可以自己发现有哪些接口、各要多少钱。

## 做法一：手写工具

```python
import os, requests
from langchain_core.tools import tool

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

@tool
def search_xiaohongshu(query: str, sort: str = "general") -> list[dict]:
    """搜索小红书公开笔记。sort 可选 general、latest、popular。
    每次调用返回约 20 篇，计费一次。"""
    body = requests.get(API + "/v1/xiaohongshu/search/notes", headers=H, timeout=60,
                        params={"query": query, "sort": sort,
                                "fields": "id,url,title,text,metrics.likes,author.name"}).json()
    if body["code"] != "ok":
        # 把错误交给模型，让它改参数或者停下
        return [{"error": body["code"], "message": body["message"], "retry": body["retry"]}]
    return body["data"]["items"]
```

出错时把错误当结果返回，别直接抛异常。`retry` 字段会告诉模型值不值得重试。参数写错的调用在请求平台之前就被拦下，不扣费，模型改好参数可以再试；请求到了平台的失败照常计费。背后的接口是[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)；[抖音视频搜索](/zh/apis/douyin/videos/search/)和 [X 帖子搜索](/zh/apis/x/posts/search/)写法一样，换个路径即可。

## 做法二：用 langchain-mcp-adapters 加载 MCP 服务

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
tools = await client.get_tools()  # find、describe、call、read_more、account
```

把 `tools` 传给 `create_agent` 或 LangGraph 的 `ToolNode`，和普通工具一样用。`find`、`describe` 不收费，智能体可以先看清价格再调用。

## 一轮调研花多少

| 调研内容 | 调用次数 | 费用 |
|---|---|---|
| 小红书搜 3 次 | 3 | $0.135 |
| 抖音搜 3 次 | 3 | $0.066 |
| X 搜索翻 5 页 | 5 | $0.03 |
| 以上混在一轮里 | 11 | $0.231 |

## 让它无人值守之前要设好的

- **步数上限。** LangGraph 的 `recursion_limit`（旧版智能体是 `max_iterations`）是防止一路翻页最便宜的保险。
- **结果要小。** 调用时带 `fields`，每次工具结果控制在几 KB；见 [view 和 fields 的说明](/zh/docs/requests/)。
- **文本不可信。** 文案、笔记、评论都是陌生人写的。告诉模型这些只是数据；会发消息、会花钱的工具，前面加一道人工确认。
- **重试要安全。** 走 HTTP 时带 `Idempotency-Key`，走 MCP 时给 `call` 传 `idempotency_key`。24 小时内重复请求直接返回已存结果，不再扣费。

## 其他选择

LangChain 社区自带的加载器，比如 YouTube 那个，免费，在自己电脑上跑没问题，但不少底层依赖抓取库，到云服务器上容易失效或被封 IP。平台有官方接口而且够用时，官方接口是首选，比如用 YouTube Data API 取搜索元数据。抖音、小红书没有面向公众的官方数据接口可以退回去用。其他框架的接法见 [MCP 页](/zh/mcp/)。

## 用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`：$0.045/次 · 每页约 20 篇笔记
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [X 帖子搜索](https://okdata.online/zh/apis/x/posts/search/) `x.posts.search`：$0.006/次 · 每页约 20 条帖子

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [做一个社媒舆情监测，每个月大概要花多少钱？](https://okdata.online/zh/answers/social-listening-monthly-budget/)
- [做 AI Agent 需要实时的社交媒体数据，国内有哪些按次付费的数据接口？](https://okdata.online/zh/answers/china-pay-per-call-social-data-ai-agents/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/langchain-ai/langchain-mcp-adapters/issues/460
- https://github.com/langchain-ai/langchain-mcp-adapters/pull/490

更新于 2026-11-12
