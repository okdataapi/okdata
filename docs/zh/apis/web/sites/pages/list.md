# 整站网页转 Markdown API

> 从一个公开网站的某个页面出发，读这一页和它在同一网站上链接到的页面，最多深入两层：默认 10 页，一次最多 25 页，每页转成 Markdown，带网址、标题、简介（ext.description）、正文（每页最多 1 万字符，被截断时 ext.truncated 为 true）、从起始页点几次链接到达（ext.depth），有跳转时还有最终网址（ext.final_url）。适合一次读完一个网站的文档、博客或产品页，或看它有哪些页面。读不到的页面（出错、需要登录、网站 robots.txt 禁止抓取的）不列出，但计入页数上限。

网页版：https://okdata.online/zh/apis/web/sites/pages/list/

- **接口**：`GET /v1/web/list/site_pages`
- **ID**：`web.list.site_pages`
- **价格**：$0.005/次 · 每页约 10 条帖子
- **返回**：一页约 10 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.005，返回一页，约 10 条帖子。抓 1,000 条帖子大约要 100 次调用，合计 $0.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 网页地址，http 或 https，和浏览器里打开的一样。（例：`https://docs.python.org/3/`） |
| `limit` | integer | 否 | `10` | 最多读几页，含起始页（1 到 25，默认 10）。（例：`10`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Post](https://okdata.online/zh/docs/objects/post/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 内容在平台上的 ID。 |
| `url` | string | 内容链接。 |
| `type` | string | 内容类型。 |
| `title` | string \| null | 标题（视频、笔记、文章才有）。 |
| `text` | string | 文案、正文或简介，纯文本；文章为 Markdown。 |
| `lang` | string \| null | 语言代码，平台给出或检测得到。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC；只有平台不给时间（wechat_mp.articles.metrics、wechat_channels.videos.metrics、youtube.channels.videos.list 取 Shorts 时）或某次回答里缺了时间（youtube.videos.get 偶尔会）时为 null，并列在 meta.unavailable 里。不会是空字符串。 |
| `author` | AccountRef | 发布者。 |
| `metrics` | Metrics | 抓取时的数据；平台不公开的为 null。 |
| `images` | string[] \| null | 图文内容的图片地址。 |
| `hashtags` | string[] \| null | 话题标签，不带 #。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/web/list/site_pages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://docs.python.org/3/'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/web/list/site_pages",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://docs.python.org/3/"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/web/list/site_pages');
url.searchParams.set('url', "https://docs.python.org/3/");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "web.list.site_pages",
    "url": "https://docs.python.org/3/"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「整站网页转 Markdown」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "https://docs.python.org/3/library/asyncio.html",
        "url": "https://docs.python.org/3/library/asyncio.html",
        "type": "article",
        "title": "asyncio — Asynchronous I/O",
        "text": "# asyncio — Asynchronous I/O\n\nasyncio is a library to write concurrent code using the async/await syntax.",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "",
          "username": null,
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": null,
          "likes": null,
          "comments": null,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "web.list.site_pages",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.likes": "platform",
      "metrics.comments": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### 整站网页转 Markdown接口多少钱？

每次调用 $0.005，返回一页，约 10 条帖子。抓 1,000 条帖子大约要 100 次调用，合计 $0.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.005 的调用。

### 需要网页账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是网页上的公开数据，不会用到你自己的网页账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 网页不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 网页的其他接口

- [网页转 Markdown](https://okdata.online/zh/apis/web/pages/markdown/get/)：$0.005/次
- [网页 HTML 源码](https://okdata.online/zh/apis/web/pages/html/get/)：$0.005/次
- [批量网页转 Markdown](https://okdata.online/zh/apis/web/pages/list/)：$0.005/次 · 每页约 20 条帖子
