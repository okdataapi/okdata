网页版：https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/

# 怎么监控竞品公众号每天发了什么？

> 每天一份竞品公众号简报：谁发了新文章、头条放了什么，头条再查阅读、点赞和全文。用到的公众号接口、费用和代码。

**简短回答：**每个竞品公众号每天用 okdata 的历史文章接口查一次（每次 $0.028，返回最新 10 篇的标题、链接和头条位置，列表里一般不带阅读和点赞）。头条的阅读和点赞用文章互动数据接口查（每篇 $0.045），全文用文章详情接口取（每篇 $0.022）。盯 8 个竞品，三样加起来一个月 $22.80。

一个护肤品牌盯着 8 个竞品的公众号，团队每天早上只想看一条消息：昨天谁发了文，头条推的是什么，头条到现在有多少阅读。这份简报每个竞品调一次[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)，要看数字的头条调一次[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)，想细读的头条再调一次[公众号文章详情](/zh/apis/wechat_mp/articles/get/)。

## 每次调用拿到什么

- **历史文章列表**：每篇的标题、链接、摘要、封面和发布时间。加 `view=full` 还有 `ext.position`，表示这篇在当次推送里的位置：1 是头条，2 以后是次条。列表里一般不带阅读和点赞，这两个字段返回 null。
- **文章互动数据**，按文章链接查：查询那一刻的阅读、点赞、在看（`view=full` 时在 `ext.recommends`）、分享、收藏和评论数。
- **文章详情**，同一个链接：全文。

头条位置能看出对方当天押宝在什么内容上，大部分阅读也落在头条，所以互动数据的钱花在头条上最值。次条天生只分到一小部分阅读。

## 费用

| 用法 | 每月调用 | 每月费用 |
|---|---|---|
| 8 个竞品，每天查一次列表 | 240 | $6.72 |
| 再加每天头条的阅读和点赞 | +240 | $17.52 |
| 再加每天头条的全文 | +240 | $22.80 |
| 25 个竞品，只查列表 | 750 | $21.00 |

互动数据是一篇一次，花费跟着竞品的发文量走，跟盯几个号关系不大。一个号每天推 4 篇、每篇都要数字的话，光这一个号每月就是 120 次互动数据调用，$5.40。只看头条，每天就是一次。

每个竞品的原始 ID（gh_ 开头）只需要查一次，用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)按名称找，每返回一个号 $0.064。

## 早报脚本

```python
import os, datetime, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
RIVALS = {"品牌A": "gh_aaaaaaaaaaaa", "品牌B": "gh_bbbbbbbbbbbb"}
since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)).isoformat()

lines = []
for name, gh in RIVALS.items():
    body = requests.get(API + "/v1/wechat_mp/list/account_articles", headers=H, timeout=60,
                        params={"id": gh, "view": "full"}).json()
    if body["code"] != "ok":
        lines.append(f"{name}：没查到（{body['code']}）")
        continue
    for a in body["data"]["items"]:
        if a["published_at"] < since:
            continue
        if a.get("ext", {}).get("position") != 1:
            lines.append(f"{name}【次条】{a['title']}\n{a['url']}")
            continue
        stats = requests.get(API + "/v1/wechat_mp/metrics/article", headers=H, timeout=60,
                             params={"url": a["url"]}).json()
        reads = stats["data"]["item"]["metrics"]["views"] if stats["code"] == "ok" else None
        lines.append(f"{name}【头条】{a['title']}，阅读 {reads if reads is not None else '暂无'}\n{a['url']}")

print("\n".join(lines) or "昨天没有新文章。")
```

## 看数字时别比歪了

- 阅读数会连涨好几天。第二天早上查的头条，和上周发、过了 7 天才查的头条放在一起比，前者肯定吃亏。要横向比较，就隔一周再查一次互动数据，同样的时间跨度对同样的时间跨度。
- 历史文章列表里的 `metrics.views` 和 `metrics.likes` 一般是 null，`meta.unavailable` 会写明。把它当成未知，别当成 0，数字以互动数据接口为准。
- 微信把超过 10 万的阅读显示成“10万+”，所以特别火的头条会返回 100001；加 `view=full` 时 `ext.reads_capped` 会标出来。
- 账号是公开的，文章版权归作者。简报里写摘要、附链接，别整篇转载。

## 其他做法

自己在微信里关注这几个号也行，不花钱，三四个竞品、有人每天看的话完全够。要看行业榜单、长期的阅读曲线，会员制的公众号数据平台更合适。如果还想把竞品的抖音、小红书、微博动态放进同一份简报，可以看[竞品监测](/zh/solutions/competitor-monitoring/)。

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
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

- https://github.com/rachelos/we-mp-rss/issues/398
- https://github.com/rachelos/we-mp-rss/issues/393

更新于 2026-11-12
