网页版：https://okdata.online/zh/answers/wewe-rss-alternative-no-weread-account/

# wewe-rss 的微信读书账号总进小黑屋，有不用账号的替代方案吗？

> wewe-rss 依赖微信读书账号，账号进小黑屋或登录失效，公众号订阅就断。改用 API key 订阅公众号的做法、费用和代码。

**简短回答：**有。把微信读书账号换成一次 API 调用：每个公众号先查一次原始 ID，之后用 okdata 的公众号历史文章接口拉最新 10 篇，每次 $0.022。30 个号每天查一次，一个月 $19.80，没有会过期的登录态，也没有会被封的账号。

wewe-rss 的订阅隔三差五停更，打开后台一看，要么微信读书账号又进了小黑屋，要么全部报 401，得有人重新扫码。问题出在账号上，订阅本身没毛病。把账号换成 API key，订阅的样子不变：每个关注的公众号，用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)拉最新的 10 篇，带标题、链接、摘要和发布时间。全程没人登录，自然也不会半夜过期。

## 读书账号为什么会被关小黑屋

wewe-rss 是借微信读书来读公众号更新的，每刷新一个订阅，都是这一个账号在发请求。40 个订阅每小时刷一遍，微信读书就会把账号暂停到第二天；放着不管，登录态过几天也会失效。多加几个读书账号能分摊压力，可要盯的登录也跟着变多。

## 换成 API 之后怎么接

1. **每个号查一次 ID。** [公众号搜索](/zh/apis/wechat_mp/accounts/search/)按名称搜，返回原始 ID（gh_ 开头）。wewe-rss 里的订阅 ID 用不上，把 gh_ ID 记在每个订阅旁边就行。
2. **定时查新文章。** 每个号调一次历史文章接口，拿到最新一页，和上次见过的链接比一下，新的留下。
3. **想推到哪就推到哪。** 生成 RSS 文件、写进数据库、发到群机器人都可以。

## 每月花多少

| 用法 | 每月调用 | 每月费用 |
|---|---|---|
| 30 个号，每天查 1 次 | 900 | $19.80 |
| 30 个号，每天查 3 次 | 2,700 | $59.40 |
| 一次性查这 30 个号的 ID | 30 次搜索 | 最多 $19.20 |

公众号搜索按返回的账号数计费，每个 $0.064，单次最多 $0.64。用完整的公众号名称去搜，返回的号少，花得也少。

## 一个最小的轮询脚本

```python
import json, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
FEEDS = ["gh_363b924965e9"]  # 公众号搜索拿到的原始 ID
seen = set(json.load(open("seen.json"))) if os.path.exists("seen.json") else set()

for gh in FEEDS:
    body = requests.get(API + "/v1/wechat_mp/list/account_articles",
                        headers=H, params={"id": gh}, timeout=60).json()
    if body["code"] != "ok":
        print(gh, body["code"], body["message"])
        continue
    for a in body["data"]["items"]:
        if a["url"] not in seen:
            seen.add(a["url"])
            print(a["published_at"], a["title"], a["url"])

json.dump(sorted(seen), open("seen.json", "w"))
```

## 切换前要知道的

- 每天查一次，只要第一页就够了。往前翻页，每页单独计一次费。
- 列表里一般不带阅读数和点赞数，返回 null，响应里的 `meta.unavailable` 会写明。订阅源很少用得上这两个数，真要的话用[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)逐篇查，每篇 $0.035。
- 全文是另一个接口：[公众号文章详情](/zh/apis/wechat_mp/articles/get/)，每篇 $0.022。大多数 RSS 阅读器有链接和摘要就够用。
- 只返回公开发布的文章，被删的文章自然就没了。

## 什么时候继续用 wewe-rss 更合适

自己看的三五个订阅，wewe-rss 免费、能自部署，刷新频率调低一些，读书账号大多数时候不会出事。如果只关心一个号而且号是你自己的，微信官方接口就能免费列出已发布的图文。订阅几十个号，或者这条订阅后面接着不能停的流程，比如每天的[竞品监测](/zh/solutions/competitor-monitoring/)简报，换 API 才划算。全部价格见[价格页](/zh/pricing/)。

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.022/次 · 每页约 10 篇文章
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.035/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [想在公众号投放广告，怎么找到某个领域的号？](https://okdata.online/zh/answers/find-wechat-official-accounts-by-topic/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss 授权老过期要重新扫码，怎么让公众号订阅一直跑下去？](https://okdata.online/zh/answers/wechat-mp-login-expired-keep-feed-running/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/cooderl/wewe-rss/issues/458
- https://github.com/cooderl/wewe-rss/issues/211

更新于 2026-11-12
