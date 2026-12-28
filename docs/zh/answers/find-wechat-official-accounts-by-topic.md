网页版：https://okdata.online/zh/answers/find-wechat-official-accounts-by-topic/

# 想在公众号投放广告，怎么找到某个领域的号？

> 整理某个细分领域的公众号投放名单：按关键词搜号，比较头条阅读和发文频率，再看最近的文章。用到的接口、费用和代码。

**简短回答：**用 okdata 的公众号搜索搜几个细分关键词，每次最多返回 10 个号，加 view=full 带头条平均阅读和发文频率，按返回的号计费，每个 $0.064。再用历史文章接口看入围名单最近 10 篇，每个号 $0.028；列表里一般不带阅读，每篇的阅读要用文章互动数据接口另查，每篇 $0.045。5 个关键词加 15 个入围号，最多 $3.62，150 篇都查阅读的话是 $10.37。

一个露营装备品牌有六个公众号投放名额，需要一份目标用户真正在看的号的名单。第一轮靠关键词：用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)搜露营、户外装备、徒步这类词，返回匹配的号；加上 `view=full`，每个号都带上排序要用的数据：头条平均阅读、平均点赞、每周发文数和最近一次发文时间。第二轮看入围的号到底发什么，用[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)，这些文章表现如何，用[公众号文章互动数据](/zh/apis/wechat_mp/articles/metrics/)查。

## 具体怎么做

1. **先撒网。** 搜四到六个关键词，多用用户嘴里的说法，少用你们内部的品类名。换个说法，搜出来的号就不一样。
2. **排序筛选。** 一个月没更新的号先去掉，剩下的按 `ext.avg_top_read` 排序。看一眼 `ext.owner`，竞品自己运营的号、打包卖号的传媒公司都能认出来。
3. **付钱前先读。** 前 15 个号各拉最近 10 篇，看头条放什么内容、有没有接过同类品牌的广告。列表里一般不带阅读，想看每篇阅读稳不稳，就把文章链接逐篇传给互动数据接口；很多时候只查头条就够了。

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(word):
    body = requests.get(API + "/v1/wechat_mp/search/accounts", headers=H, timeout=60,
                        params={"query": word, "view": "full"}).json()
    return body["data"]["items"] if body["code"] == "ok" else []

found = {}
for word in ["露营", "户外装备", "徒步"]:
    for acc in search(word):
        found[acc["id"]] = acc  # 同一个号可能被几个词搜到

ranked = sorted(found.values(), key=lambda a: a.get("ext", {}).get("avg_top_read") or 0, reverse=True)
for a in ranked[:15]:
    e = a.get("ext", {})
    print(a["name"], a["id"], e.get("avg_top_read"), e.get("articles_per_week"), e.get("last_published_at"))
```

## 费用

| 步骤 | 调用 | 最多花费 |
|---|---|---|
| 5 个关键词，每次满一页 | 5 | $3.20 |
| 15 个入围号，各取最近 10 篇 | 15 | $0.42 |
| 搜索加列表 | 20 | $3.62 |
| 这 150 篇的阅读 | 150 | $6.75 |
| 全部 | 170 | $10.37 |

搜索按返回的号计费，一个窄关键词只搜出 4 个号，就比塞满一页的宽泛词便宜。同一个关键词往后翻页，每页单独算一次。

## 搜索告诉不了你的

- 它搜的是号，不是文章。一个主要写汽车、偶尔写过一篇爆款露营文的号，搜露营是搜不到的。
- 结果里的粉丝数是第三方估算。头条阅读更靠谱，详见[怎么查公众号粉丝数](/zh/answers/wechat-official-account-follower-count/)。
- 报价、读者画像、接过哪些客户，公开数据里都没有，只能直接问号主。

## 其他渠道

微信里的搜一搜免费，随手看十来个号足够了。微信官方的公众号广告互选平台列着愿意接广告的号，数据经过后台核验、价格明码标出，真到下单的时候走这里更稳妥。专做公众号投放的代理商手里也有自己的号库。想快速拉一份宽口径、能排序的初筛名单，用接口最快；在小红书、抖音、B 站上做同样的事，可以看[达人发现](/zh/solutions/creator-discovery/)。

## 用到的接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`：$0.045/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么监控竞品公众号每天发了什么？](https://okdata.online/zh/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss 授权老过期要重新扫码，怎么让公众号订阅一直跑下去？](https://okdata.online/zh/answers/wechat-mp-login-expired-keep-feed-running/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://www.woshipm.com/marketing/3252699.html
- https://github.com/rachelos/we-mp-rss/issues/36

更新于 2026-11-12
