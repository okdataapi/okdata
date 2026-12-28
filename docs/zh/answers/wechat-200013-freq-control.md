网页版：https://okdata.online/zh/answers/wechat-200013-freq-control/

# 抓公众号文章一直报 200013 freq control，怎么解决？

> 200013（freq control）是微信对你登录的公众号后台账号限流。为什么会触发、怎么不靠自己的账号抓取公众号文章，以及批量回溯的费用。

**简短回答：**200013 是微信对你工具所用的公众号后台账号限流，放慢速度或轮换账号只能推迟它。改用 API key 抓取，你自己的账号就不在请求链路里了：okdata 的公众号历史文章每页 10 篇，每页 $0.028，回溯 40 个号、每个 300 篇共 1,200 次调用，$33.60。

开始回溯 40 个公众号的历史文章，前二十分钟一切正常，然后每个请求都回 `ret=200013, freq control`，接下来到第二天都动不了。真正管用的办法，是别再用你自己的微信账号发这些请求。用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)接口按页拉每个号的文章，只需要 API key，你这边没有后台登录，也就没有账号可被限流。

## 200013 到底是什么

从 mp.weixin.qq.com 读文章列表的爬虫，先用你名下的公众号登录后台，再以这个账号的身份调用后台的文章搜索。微信按账号计数，超过阈值就返回 200013，把这个功能封上几个小时。换 IP 没用，因为限制挂在账号上。常见的绕法是拉长请求间隔、准备好几个后台账号轮换，结果一次回溯要拖好几天，还多出一堆会过期的登录。

## 改写后的回溯脚本

历史文章接口每次返回 10 篇和下一页的 cursor。按你 key 的限速来调用，遇到可以重试的错误就重试：

```python
import os, time, uuid, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    key = str(uuid.uuid4())  # 重试用同一个 key，已经成功的那次不会再扣费
    for _ in range(5):
        r = requests.get(API + path, params=params, timeout=90,
                         headers={**H, "Idempotency-Key": key})
        body = r.json()
        if body["code"] == "ok":
            return body
        if body.get("retry") in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 5)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']}")
    raise RuntimeError("重试 5 次仍失败")

def history(gh):
    cursor = None
    while True:
        body = call("/v1/wechat_mp/list/account_articles", id=gh, **({"cursor": cursor} if cursor else {}))
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]
```

## 回溯一次要多少钱

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 1 个号，300 篇，只要列表 | 30 | $0.84 |
| 40 个号，每个 300 篇，只要列表 | 1,200 | $33.60 |
| 同上，再取其中 2,000 篇全文 | 1,200 + 2,000 | $77.60 |

请求到了平台的调用，出错也照常计费，上面脚本会重试的繁忙和超时也算，每重试一次就是一次新的调用。全文用[公众号文章详情](/zh/apis/wechat_mp/articles/get/)取。

## 仍然存在的限制

- 每个 key 有自己的限速。超了会返回 `rate_limited` 并告诉你等几秒，响应头 `X-RateLimit-Remaining` 能看出还剩多少余量。全部错误码见[错误说明](/zh/docs/errors/)。
- 平台繁忙时返回 `busy`，请求到了平台的照常计一次费，稍后重试即可。
- 只能拿到公开文章。历史文章列表里一般不带阅读数和点赞数，要的话用[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)逐篇查，每篇 $0.045。

## 想继续自己抓的话

请求之间隔几秒，每个后台账号每天的量控制得保守一点，碰到第一个 200013 当天就停手，硬顶只会让封禁更久。慢慢存档一个号，这样够用。如果是你自己的号，微信官方接口能直接返回已发布的图文，根本不走后台搜索。几十个号又赶时间的话，走 API 更快，具体做法见[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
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

- https://github.com/rachelos/we-mp-rss/issues/469
- https://github.com/wnma3mz/wechat_articles_spider/issues/12

更新于 2026-11-12
