网页版：https://okdata.online/zh/answers/export-wechat-official-account-articles/

# 怎么不登录导出一个公众号的全部历史文章？

> 不扫码、不用微信 Cookie，导出公众号全部历史文章的标题、链接和全文。用到的三个接口、费用和代码。

**简短回答：**先用 okdata 的公众号搜索拿到原始 ID（gh_…），已经知道微信号的话可以跳过这一步。再用历史文章接口翻页，每次 10 篇（每次 $0.028），最后逐篇取全文（每篇 $0.022）。全程不扫码、不用 Cookie。500 篇文章的号全文导出共 $13.04，只要标题和链接则是 $2.04。

常见的公众号导出办法都要有人用微信扫码登录，登录态一过期就失效。用 okdata 只需要一个 API key：不用微信号，不用 Cookie，不用扫码。

## 三步调用

1. **找到公众号。** [公众号搜索](/zh/apis/wechat_mp/accounts/search/)按名称搜索，返回匹配的公众号，每个结果的 `id` 就是原始 ID，比如 `gh_363b924965e9`。搜索按返回的账号数计费，一整页最多 $0.64，已经知道微信号就不必搜。
2. **列出历史文章。** [公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)传入 `id`（原始 ID 或微信号），每次返回 10 篇，从新到旧，带标题、链接和发布时间。把 `page.next_cursor` 作为 `cursor` 传回，直到 `page.has_more` 为 false。
3. **取全文。** [公众号文章详情](/zh/apis/wechat_mp/articles/get/)传入文章链接，返回纯文本全文，以及公众号和发布时间。详情里没有阅读数和点赞数，历史文章列表里一般也没有。

## 要花多少钱

| 公众号规模 | 调用次数 | 费用 |
|---|---|---|
| 500 篇，只要标题和链接 | 1 + 50 | $2.04 |
| 500 篇，含全文 | 1 + 50 + 500 | $13.04 |
| 只要最新 20 篇全文 | 1 + 2 + 20 | $1.136 |

已删除文章返回的 `not_found` 也照常计费；参数错误这类还没请求平台就被拦下的调用不扣费。

阅读和点赞要逐篇另查：[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)传文章链接，返回阅读、点赞、在看、分享、收藏和评论数，每篇 $0.045。500 篇全查要再加 $22.50。只想知道哪些文章表现好的话，只查头条（`view=full` 时 `ext.position` 为 1），或者只查最近 50 篇（$2.25），一般就够了。

## 代码

```python
import json, os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

account = get("wechat_mp/accounts/search", query="36氪")["data"]["items"][0]["id"]

cursor, articles = None, []
while True:
    body = get("wechat_mp/accounts/articles/list", id=account, **({"cursor": cursor} if cursor else {}))
    articles += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

with open("articles.jsonl", "w", encoding="utf-8") as out:
    for a in articles:
        full = get("wechat_mp/articles/get", url=a["url"])["data"]["item"]
        out.write(json.dumps(full, ensure_ascii=False) + "\n")
```

## 注意事项

- 导出的记录里没有阅读和点赞：文章详情的 `metrics.views` 和 `metrics.likes` 是 null，历史文章列表里一般也是，`meta.unavailable` 会注明。这两个数从互动数据接口取，记下查询日期：阅读数会连涨好几天。
- 新 key 自带的 $0.20 试用额度不够做一次搜索，搜索会先冻结最多 $0.64。可以直接用已知的微信号开始，或者先充值。
- 作为长任务跑时，每篇文章带一个 `Idempotency-Key`，已经成功的那篇重试时不会重复扣费。
- 文章版权属于作者。导出用于研究、监测或备份自己的号；转载时请尊重版权。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [有没有能让 AI 读公众号文章的 MCP？](https://okdata.online/zh/answers/wechat-official-account-mcp-server/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/wechat-article/wechat-article-exporter/issues/127
- https://github.com/wechat-article/wechat-article-exporter/issues/154

更新于 2026-11-12
