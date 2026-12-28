网页版：https://okdata.online/zh/answers/wechat-mp-login-expired-keep-feed-running/

# we-mp-rss 授权老过期要重新扫码，怎么让公众号订阅一直跑下去？

> we-mp-rss 这类工具靠扫码登录公众号后台抓文章，登录一过期订阅就停。不扫码也能让公众号文章订阅持续运行的办法、费用和代码。

**简短回答：**把登录这一环拿掉：用 API key 拉公众号的最新文章，不再依赖扫码得来的后台会话。okdata 的公众号历史文章接口每次返回 10 篇，每次 $0.028。15 个号每天查两次，一个月 $25.20，没有任何东西会过期。

内容团队盯着 15 个行业号，希望每天中午前把新文章推到群里，周末和节假日没人扫码的时候也照常推。扫码登录恰恰做不到这一点。改用 API key 拉文章列表，登录过期的问题就不存在了：[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)每次返回一个号最新的 10 篇，整个流程里没有二维码。

## 为什么总要重新扫码

we-mp-rss 这类工具先用你自己的公众号扫码登录公众号后台（mp.weixin.qq.com），再借后台的搜索功能读别的号的文章列表。这个登录态只能撑几天，一过期所有订阅都停下来，提示你重新授权。后台因为请求太频繁限流的时候，也会弹出同样的提示，所以很难分清到底是过期了还是被限了。

## 让订阅一直跑

1. 用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)把每个号的原始 ID（gh_ 开头）查一次存下来。
2. 每天两次，对每个 ID 调用历史文章接口，留下没见过的链接。
3. 把新文章推到群机器人、RSS 文件或者数据库。

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
WEBHOOK = os.environ["CHAT_WEBHOOK_URL"]  # 飞书、企业微信或 Slack 机器人

def new_articles(gh, seen):
    body = requests.get(API + "/v1/wechat_mp/list/account_articles",
                        headers=H, params={"id": gh, "fields": "title,url,published_at"},
                        timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{gh}: {body['code']} {body['message']}")
    return [a for a in body["data"]["items"] if a["url"] not in seen]

seen = set()  # 实际任务里从磁盘读
for a in new_articles("gh_363b924965e9", seen):
    requests.post(WEBHOOK, json={"text": f"{a['title']}\n{a['url']}"}, timeout=30)
```

## 费用

| 公众号数 | 每天查几次 | 每月调用 | 每月费用 |
|---|---|---|---|
| 15 | 2 | 900 | $25.20 |
| 15 | 6 | 2,700 | $75.60 |
| 50 | 1 | 1,500 | $42.00 |

大部分公众号一天最多发一次，查得比一天两次更勤，基本也查不到更多新东西。请求到了平台的失败调用也照常计费。

## 能拿到什么、拿不到什么

- 只有公开发布的内容：标题、链接、摘要、发布时间。列表里一般不带阅读数和点赞数（为 null，在 `meta.unavailable` 里列出来），要的话用[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)逐篇查，每篇 $0.045。
- 全文要另调[公众号文章详情](/zh/apis/wechat_mp/articles/get/)，每篇 $0.022。
- 公众号做了账号迁移的话要重新搜一次，迁移后的新号原始 ID 不一样。

## 什么情况下继续扫码也行

we-mp-rss 免费，几个自己看的订阅，隔几天扫一次码不算麻烦，把它的授权过期通知配好，当天就能知道。如果关心的号就是你自己的，微信官方接口可以直接列出已发布的图文，不需要任何第三方。要给团队每天准时推送的，可以看看[竞品监测](/zh/solutions/competitor-monitoring/)的做法。

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [想在公众号投放广告，怎么找到某个领域的号？](https://okdata.online/zh/answers/find-wechat-official-accounts-by-topic/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/rachelos/we-mp-rss/issues/417
- https://github.com/rachelos/we-mp-rss/issues/413
- https://github.com/rachelos/we-mp-rss/issues/418

更新于 2026-11-12
