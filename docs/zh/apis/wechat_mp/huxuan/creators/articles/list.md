# 互选公众号文章 API

> 互选公众号在一段日期内的文章，可选全部或互选订单，可按标题关键词：标题、链接、时间、阅读、点赞和转发。

网页版：https://okdata.online/zh/apis/wechat_mp/huxuan/creators/articles/list/

- **接口**：`GET /v1/wechat_mp/huxuan/creators/articles/list`
- **ID**：`wechat_mp.huxuan.creators.articles.list`
- **价格**：$0.19/次 · 每页约 20 篇文章
- **返回**：一页约 20 篇文章（`data.items`，Post 对象）
- **状态**：预览
- **适合**：找博主、内容调研

## 价格

每次调用 $0.19，返回一页，约 20 篇文章。抓 1,000 篇文章大约要 50 次调用，合计 $9.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 互选公众号 ID：互选达人搜索结果里的 id。（例：`wx53ae5982c506aaac`） |
| `start_date` | string | 是 |  | 开始日期，YYYY-MM-DD。（例：`2026-10-27`） |
| `end_date` | string | 是 |  | 结束日期，YYYY-MM-DD。（例：`2026-11-26`） |
| `query` | string | 否 |  | 只看标题含这些词的。（例：`AI`） |
| `type` | string: all / sponsored | 否 | `all` | 全部或互选订单文章。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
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
curl -G "https://api.okdata.online/v1/wechat_mp/huxuan/creators/articles/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=wx53ae5982c506aaac' \
  --data-urlencode 'start_date=2026-10-27' \
  --data-urlencode 'end_date=2026-11-26'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/huxuan/creators/articles/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "wx53ae5982c506aaac", "start_date": "2026-10-27", "end_date": "2026-11-26"},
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
const url = new URL('https://api.okdata.online/v1/wechat_mp/huxuan/creators/articles/list');
url.searchParams.set('id', "wx53ae5982c506aaac");
url.searchParams.set('start_date', "2026-10-27");
url.searchParams.set('end_date', "2026-11-26");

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
    "capability": "wechat_mp.huxuan.creators.articles.list",
    "id": "wx53ae5982c506aaac",
    "start_date": "2026-10-27",
    "end_date": "2026-11-26"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「互选公众号文章」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "MzA5NTI3MjIwMA==_2650981234_1",
        "url": "https://mp.weixin.qq.com/s/k3Fq9xYbT0aP2mWnR8sVdA",
        "type": "article",
        "title": "一家 12 人的出海团队，怎么做第一年的增长",
        "text": "## 先说结论\n\n第一年最值钱的不是投放，而是……",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "MzA5NTI3MjIwMA==",
          "username": "chuhai_growth",
          "name": "出海增长笔记",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": null,
          "verified": true
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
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
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.huxuan.creators.articles.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.19",
      "currency": "USD",
      "balance_after": "9.81"
    },
    "unavailable": {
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

### 互选公众号文章接口多少钱？

每次调用 $0.19，返回一页，约 20 篇文章。抓 1,000 篇文章大约要 50 次调用，合计 $9.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.19 的调用。

### 需要微信公众号账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是微信公众号上的公开数据，不会用到你自己的微信公众号账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 微信公众号不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 微信公众号的其他接口

- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/)：$0.064/条 · 每次最多 $0.64
- [公众号历史文章](https://okdata.online/zh/apis/wechat_mp/accounts/articles/list/)：$0.022/次 · 每页约 10 篇文章
- [公众号文章详情](https://okdata.online/zh/apis/wechat_mp/articles/get/)：$0.022/次
- [公众号资料](https://okdata.online/zh/apis/wechat_mp/accounts/get/)：$0.022/次
- [公众号文章评论](https://okdata.online/zh/apis/wechat_mp/articles/comments/list/)：$0.035/次 · 每页约 20 条评论
- [公众号文章互动数据](https://okdata.online/zh/apis/wechat_mp/articles/metrics/)：$0.035/次
- [公众号评论回复](https://okdata.online/zh/apis/wechat_mp/comments/replies/list/)：$0.035/次 · 每页约 3 条评论
- [公众号主体信息](https://okdata.online/zh/apis/wechat_mp/accounts/owner/get/)：$0.19/次
- [互选公众号达人搜索](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/search/)：$0.19/次 · 每页约 30 位达人
- [互选公众号达人详情](https://okdata.online/zh/apis/wechat_mp/huxuan/creators/get/)：$0.095/次
- [互选公众号文章详情](https://okdata.online/zh/apis/wechat_mp/huxuan/articles/get/)：$0.095/次
- [公众号文章详情（含阅读数）](https://okdata.online/zh/apis/wechat_mp/articles/full/get/)：$0.075/次
- [公众号热门文章榜](https://okdata.online/zh/apis/wechat_mp/articles/trending/)：$0.075/次 · 每页约 50 篇文章
- [公众号绑定的视频号](https://okdata.online/zh/apis/wechat_mp/accounts/channel/get/)：$0.38/次
- [公众号低粉爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/breakouts/list/)：$0.075/次 · 每页约 50 条帖子
- [公众号10万+和原创爆文榜](https://okdata.online/zh/apis/wechat_mp/articles/top/list/)：$0.012/次 · 每页约 50 条帖子
- [公众号头条阅读增长榜](https://okdata.online/zh/apis/wechat_mp/accounts/trending/)：$0.012/次 · 每页约 20 个账号
- [公众号文章库检索](https://okdata.online/zh/apis/wechat_mp/articles/search/)：$0.009/次 · 每页约 20 篇文章
