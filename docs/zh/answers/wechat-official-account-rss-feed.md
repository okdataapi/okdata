网页版：https://okdata.online/zh/answers/wechat-official-account-rss-feed/

# 公众号怎么用 RSS 订阅？

> 微信不提供 RSS。用公众号的文章列表生成一个标准 RSS 源，放在任何地方，用任何阅读器订阅。费用和代码。

**简短回答：**微信没有 RSS，只能自己生成：调用 okdata 的公众号历史文章接口（每次 $0.028，返回最新 10 篇），把结果写成 RSS 文件让阅读器去拉。一个号每天刷新两次，每月 $1.68；二十个号是 $33.60。

别的订阅都在 Reeder、Inoreader 或 Folo 里看，唯独关心的那几个公众号只能在微信里刷。微信从来没提供过 RSS，所以订阅源得自己生成。真正需要数据的部分很小：[公众号历史文章](/zh/apis/wechat_mp/accounts/articles/list/)返回一个号最新的 10 篇文章，带标题、链接、摘要和发布时间，正好一一对应 RSS 的 item。脚本把它写进 `feed.xml`，阅读器像订阅普通网站一样去拉这个文件。

## 步骤

1. 用[公众号搜索](/zh/apis/wechat_mp/accounts/search/)查一次这个号的原始 ID（gh_ 开头），每返回一个号 $0.064。
2. 定时跑下面的脚本，用 cron、GitHub Actions 或者一台小服务器都行。
3. 把 `feed.xml` 放到阅读器访问得到的地方：静态托管、对象存储，阅读器装在同一台机器上的话放本地文件夹也可以。

```python
import os, requests
from email.utils import format_datetime
from datetime import datetime
from xml.sax.saxutils import escape

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
GH = "gh_363b924965e9"

body = requests.get(API + "/v1/wechat_mp/list/account_articles", headers=H,
                    params={"id": GH}, timeout=60).json()
if body["code"] != "ok":
    raise SystemExit(f"{body['code']}: {body['message']}")

items, name = [], GH
for a in body["data"]["items"]:
    name = a["author"]["name"] or name
    date = format_datetime(datetime.fromisoformat(a["published_at"].replace("Z", "+00:00")))
    items.append(f"<item><title>{escape(a['title'] or '')}</title><link>{escape(a['url'])}</link>"
                 f"<guid>{escape(a['url'])}</guid><pubDate>{date}</pubDate>"
                 f"<description>{escape(a['text'])}</description></item>")

rss = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
       f"<title>{escape(name)}</title><link>https://mp.weixin.qq.com/</link>"
       f"<description>{escape(name)}（okdata 生成）</description>{''.join(items)}</channel></rss>")
open("feed.xml", "w", encoding="utf-8").write(rss)
```

## 多久刷新一次，要花多少

每刷新一次，每个号就是一次调用，不管有没有新文章。

| 订阅数 | 每天刷新 | 每月调用 | 每月费用 |
|---|---|---|---|
| 1 | 2 次 | 60 | $1.68 |
| 20 | 2 次 | 1,200 | $33.60 |
| 20 | 6 次 | 3,600 | $100.80 |

搜索时加 `view=full`，每个号都会带 `ext.articles_per_week`（每周发文数）。一周发两次的号用不着一天刷六次，刷一次就够了。

## 限制

- item 的描述是文章摘要，不是全文。想在阅读器里看全文，每篇新文章多调一次[公众号文章详情](/zh/apis/wechat_mp/articles/get/)，每篇 $0.022，记得缓存，同一篇别取两次。
- 只有公开发布的文章。删掉的文章下次刷新就没了，但阅读器里已经拉到的还在。
- 某次刷新失败的话，保留旧的 `feed.xml`，别用空文件覆盖。请求到了平台的失败调用也照常计费。

## 免费的办法

wewe-rss、we-mp-rss 这类自部署项目也能生成公众号 RSS，不花钱，代价是要一直保持一个微信读书账号或公众号后台的登录。RSSHub 也有过公众号相关的路由，用之前先确认对你关注的号还管用。自己看的几个订阅，用这些项目很合适；别人或者别的系统要依赖的订阅源，走 API 更稳。各接口价格见[价格页](/zh/pricing/)。

## 直接用开源仓库

我们开源了 [wechat-rss](https://github.com/okdataapi/wechat-rss)：fork 之后在列表里写上公众号，GitHub Actions 每天定时更新，GitHub Pages 发布 RSS 和 Atom 订阅地址，不用扫码，也不用自己的服务器。

## 用到的接口

- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`：$0.028/次 · 每页约 10 篇文章
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`：$0.064/条 · 每次最多 $0.64

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [公众号文章的阅读数和点赞数，有接口能拿吗？](https://okdata.online/zh/answers/wechat-article-read-count-api/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [为什么 ChatGPT、Claude 打不开公众号文章链接？怎么让 AI 读到全文？](https://okdata.online/zh/answers/ai-read-wechat-article-link/)
- [怎么不登录导出一个公众号的全部历史文章？](https://okdata.online/zh/answers/export-wechat-official-account-articles/)
- [怎么查一个公众号的 biz 和原始 ID（gh_ 开头）？](https://okdata.online/zh/answers/find-wechat-official-account-id/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/DIYgod/RSSHub/issues/64
- https://github.com/cooderl/wewe-rss/issues/252

更新于 2026-11-29
