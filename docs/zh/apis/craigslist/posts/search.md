# Craigslist 帖子搜索 API

> 按关键词搜 Craigslist 某个城市的帖子，每页 20 条：标题和正文（已去掉电话和邮箱）、价格和货币（ext.price、ext.currency）、版块（ext.section）、所在区域（ext.location）、图片、时间和链接。category 选版块，price_min、price_max 限定价格。不提供发帖人和地图位置；不搜简历、社区帖、零工和合租帖。

网页版：https://okdata.online/zh/apis/craigslist/posts/search/

- **接口**：`GET /v1/craigslist/search/posts`
- **ID**：`craigslist.search.posts`
- **价格**：$0.0035/次 · 每页约 20 条帖子
- **返回**：一页约 20 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.0035，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`bicycle`） |
| `city` | string | 否 |  | Craigslist 城市站点：craigslist.list.areas 结果里的 id，如 newyork、sfbay、london；不填为 newyork。（例：`newyork`） |
| `category` | string: for_sale / cars_trucks / electronics / furniture / housing_apartments_houses / housing_sublets_temporary / jobs / services / events | 否 | `for_sale` | 版块：for_sale（默认，全部出售）、cars_trucks（汽车）、electronics（电子产品）、furniture（家具）、housing_apartments_houses（整租房源）、housing_sublets_temporary（转租和短租）、jobs（招聘）、services（服务）或 events（活动）。 |
| `price_min` | string | 否 |  | 最低价，按帖子的货币（美国城市为美元），取整数。（例：`100`） |
| `price_max` | string | 否 |  | 最高价，按帖子的货币，取整数。（例：`800`） |
| `sort` | string: newest / price_asc / relevance | 否 | `newest` | 排序：最新 newest（默认）、价格升序 price_asc 或相关度 relevance。 |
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
curl -G "https://api.okdata.online/v1/craigslist/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=bicycle'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/craigslist/search/posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "bicycle"},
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
const url = new URL('https://api.okdata.online/v1/craigslist/search/posts');
url.searchParams.set('query', "bicycle");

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
    "capability": "craigslist.search.posts",
    "query": "bicycle"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Craigslist 帖子搜索」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7956190523",
        "url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM",
        "type": "text",
        "title": "1978 Raleigh Competition GS",
        "text": "Good condition 78 Raleigh bike.  Made in England and decals show that plus original seller in PA.",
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
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "craigslist.search.posts",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### Craigslist 帖子搜索接口多少钱？

每次调用 $0.0035，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Craigslist账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Craigslist上的公开数据，不会用到你自己的Craigslist账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Craigslist不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Craigslist的其他接口

- [Craigslist 城市站点](https://okdata.online/zh/apis/craigslist/areas/list/)：$0.0025/次 · 每页约 707 条结果
- [Craigslist 类目](https://okdata.online/zh/apis/craigslist/categories/list/)：$0.0025/次 · 每页约 178 条结果
- [Craigslist 搜索联想词](https://okdata.online/zh/apis/craigslist/suggestions/list/)：$0.0025/次 · 每页约 12 条榜单
- [Craigslist 帖子详情](https://okdata.online/zh/apis/craigslist/posts/get/)：$0.0025/次
