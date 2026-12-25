网页版：https://okdata.online/zh/answers/wechat-article-link-mid-idx-sn/

# 公众号文章链接里的 mid、idx、sn 是什么意思，为什么有两种链接格式？

> 公众号文章长链接里写着账号（__biz）、哪一次群发（mid）、文章在这次群发里的位置（idx）和签名（sn）；/s/ 短链把四个都藏起来了。哪些参数要留、哪些能删，以及怎么去重。

**简短回答：**长链接里，__biz 是公众号，mid 是这个号的某一次群发，idx 是文章在这次群发里的位置（1 是头条），sn 是必须和前三个对得上的签名。mp.weixin.qq.com/s/ 短链指向同一篇文章，只是不显示这些参数。okdata 的文章详情两种链接都收，每次 $0.022，返回长链接，并以 sn 作为文章 id。

公众号文章链接有两种样子。长链接来自浏览器地址栏、公众号历史消息页或大多数爬虫，长这样：`mp.weixin.qq.com/s?__biz=MzA5NTI3MjIwMA==&mid=2650412873&idx=2&sn=8c1f0e5a3d9b47e6a2c4f17b0d9e3a65&chksm=…&scene=21#wechat_redirect`。短链接是 `mp.weixin.qq.com/s/` 加一串短码，现在在微信里分享或复制链接，拿到的越来越多是这种。两种打开的是同一篇文章。麻烦出在一份数据里两种混用：同一篇文章被算两次，按链接关联对不上，RSS 阅读器因为链接换了形式又把旧文章推送一遍。

## 真正有用的四个参数

| 参数 | 例子 | 含义 |
|---|---|---|
| `__biz` | `MzA5NTI3MjIwMA==` | 公众号，见 [__biz 是什么](/zh/answers/wechat-biz-parameter/) |
| `mid` | `2650412873` | 这个号的一次群发；在同一个号内唯一 |
| `idx` | `2` | 文章在这次群发里的位置：1 是头条，2 是次条，依此类推 |
| `sn` | 32 位十六进制 | 和前三个配套的签名；微信会校验，`sn` 缺失或被改动的链接通常打不开 |

`__biz` + `mid` + `idx` 确定一篇文章，`sn` 让链接有效。其余都是会话或追踪参数，可以删掉：`chksm`（校验值，每次抓取都不一样）、`scene`、`sessionid`、`key`、`pass_ticket`、`#rd`、`#wechat_redirect`。干净的长链接只留 `__biz`、`mid`、`idx`、`sn` 四个。

## 两个实际的坑

- **链接里的 `&amp;`。**从 HTML 或 RSS 里抽出来的链接，参数之间常常是 `&amp;`，有时甚至是 `&amp;amp;`。解析或发送之前先换回 `&`。
- **离线换不了。**短码不抓一次文章，是换不出 `mid`、`idx`、`sn` 的。抓一次，存下长链接或它的 `sn`，按它去重。

## 接口怎么处理两种链接

[公众号文章详情](/zh/apis/wechat_mp/articles/get/)的 `url` 两种都收，返回全文、标题、公众号和发布时间，返回的 `url` 一般是长链接。文章的 `id` 在链接带 `sn` 时就是 `sn`，否则是 `__biz`、`mid`、`idx` 用下划线拼起来，所以不管从哪种链接开始，同一篇文章一般拿到的是同一个 `id`。[历史文章](/zh/apis/wechat_mp/accounts/articles/list/)返回的都是长链接，每篇的 `idx` 放在 `ext.position`。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 一条短链或长链换全文 | 1 | $0.022 |
| 表格里 400 条混合链接 | 400 | $8.80 |
| 1000 条链接 | 1000 | $22.00 |

## 示例：清洗、抓取、去重

```python
import html, os, requests
from urllib.parse import urlparse, parse_qs, urlencode

def clean(link):
    link = html.unescape(html.unescape(link))          # &amp;amp; -> &
    q = parse_qs(urlparse(link).query)
    keep = {k: q[k][0] for k in ("__biz", "mid", "idx", "sn") if k in q}
    return "https://mp.weixin.qq.com/s?" + urlencode(keep) if len(keep) == 4 else link

seen = {}
for link in ["https://mp.weixin.qq.com/s/k3Vq8ZtYwLr2PxN0aHd5Fg",
             "http://mp.weixin.qq.com/s?__biz=MzA5NTI3MjIwMA==&amp;mid=2650412873&amp;idx=2&amp;sn=8c1f0e5a3d9b47e6a2c4f17b0d9e3a65&amp;chksm=bc2f"]:
    r = requests.get("https://api.okdata.online/v1/wechat_mp/get/article",
                     headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
                     params={"url": clean(link), "fields": "id,url,title,published_at"}, timeout=60)
    item = r.json()["data"]["item"]
    seen.setdefault(item["id"], item)
print(len(seen), "篇不重复的文章")
```

## 限制

- 已删除的文章，以及被投诉后删除的文章，返回 `not_found`，这次调用照常计费。
- 文章详情不含阅读数和点赞数，`metrics` 里的字段为 null，`meta.unavailable` 里写明原因。
- 从文章链接取正文的更多细节，见[用代码获取公众号文章全文](/zh/answers/wechat-article-full-text-from-link/)。

## 用到的接口

- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`：$0.022/次

## 更多微信公众号内容

- [微信公众号 API](https://okdata.online/zh/apis/wechat_mp/)
- [公众号 API Python 教程：把文章转成 Markdown 给 RAG 用（2026）](https://okdata.online/zh/guides/wechat-official-account-api-python/)
- [怎么拿到一个公众号的历史文章和全文](https://okdata.online/zh/guides/wechat-official-account-articles/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [微信公众号接口每天能调多少次？能用接口读别的公众号文章吗？](https://okdata.online/zh/answers/wechat-mp-api-limits/)
- [公众号文章数据 API 多少钱？](https://okdata.online/zh/answers/wechat-official-account-api-price/)
- [为什么 ChatGPT、Claude 打不开公众号文章链接？怎么让 AI 读到全文？](https://okdata.online/zh/answers/ai-read-wechat-article-link/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [公众号次条、第三条以后的文章，阅读比头条少多少？（2026 实测）](https://okdata.online/zh/answers/wechat-headline-vs-secondary-article-reads/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [公众号文章和阅读数接口有哪些？官方接口、第三方 API、开源工具、数据平台 4 类方案怎么选（2026）](https://okdata.online/zh/compare/wechat-article-data-apis/)
- [获取微信公众号数据的几种办法：官方接口、RSS 桥接和数据接口](https://okdata.online/zh/compare/wechat-official-account-data-apis/)

## 资料来源

- [V2EX：公众号文章由 biz + mid + idx 确定，mid 在同一账号内唯一](https://www.v2ex.com/t/474105) (读取于 2026-11-12)
- [ClearURLs rules: a WeChat article link only needs __biz, mid, idx and sn; the rest is tracking (issue #13)](https://github.com/ClearURLs/Rules/issues/13) (读取于 2026-11-12)
- [Same WeChat article pushed twice when a feed switches between long and short links (rss2telegram issue #18)](https://github.com/Hootrix/rss2telegram/issues/18) (读取于 2026-11-12)
- [WeChat link with &amp;amp; escaping fails to open from Python (Stack Overflow)](https://stackoverflow.com/questions/65606060/how-can-use-python-get-this-url-from-wechat) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ClearURLs/Rules/issues/13
- https://github.com/Hootrix/rss2telegram/issues/18
- https://stackoverflow.com/questions/65606060/how-can-use-python-get-this-url-from-wechat
- https://www.v2ex.com/t/474105

更新于 2026-11-12
