# 阿里巴巴国际站采购需求（RFQ） API

> 海外买家在阿里巴巴国际站发布、等供应商报价的采购需求（RFQ），每页 20 条：要采购的商品和需求描述、数量和单位、买家国家、发布时间、剩余报价名额和平台给的需求质量星级。可按关键词、买家国家、类目、语言、数量和发布时间筛选。不含买家身份。

网页版：https://okdata.online/zh/apis/alibaba_intl/buying_requests/list/

- **接口**：`GET /v1/alibaba_intl/list/buying_requests`
- **ID**：`alibaba_intl.list.buying_requests`
- **价格**：$0.06/次 · 每页约 20 条帖子
- **返回**：一页约 20 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.06，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $3.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 否 |  | 要找的商品关键词，用英文。（例：`cnc lathe`） |
| `buyer_country` | string | 否 |  | 只看这个国家的买家。两位国家代码，如 US、DE、IN。（例：`US`） |
| `category_id` | string | 否 |  | 只看这个一级类目：阿里巴巴国际站类目 ID（一串数字）。（例：`201218604`） |
| `language` | string: en / es / pt / fr / ru / it / de / ja / ko | 否 |  | 只看用这种语言写的需求。 |
| `posted_within` | string: 1h / 3h / 12h / 24h / 3d / 7d | 否 |  | 只看这段时间内发布的。 |
| `quantity_min` | integer | 否 |  | 采购数量至少这么多。（例：`100`） |
| `quantity_max` | integer | 否 |  | 采购数量最多这么多。（例：`10000`） |
| `has_attachments` | boolean | 否 | `false` | 只看带附件（图纸、规格）的。 |
| `sort` | string: relevance / newest | 否 | `relevance` | relevance（相关度，默认）或 newest（最新发布）。 |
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
curl "https://api.okdata.online/v1/alibaba_intl/list/buying_requests" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/list/buying_requests",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/alibaba_intl/list/buying_requests');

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
    "capability": "alibaba_intl.list.buying_requests"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「阿里巴巴国际站采购需求（RFQ）」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1847911482",
        "url": "https://sourcing.alibaba.com/rfq_detail.htm?p=ID1HWS1ro1jHjIC2ajy4AtB",
        "type": "text",
        "title": "mini desktop cnc lathe machine",
        "text": "We are interested in a mini desktop CNC lathe with a bar puller. Our workpieces are Teflon.",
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
        "images": [
          "https://sc04.alicdn.com/kf/Sd49a308b3c5e4b86a9fd976b9eb11fcaY.jpg"
        ],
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
    "capability": "alibaba_intl.list.buying_requests",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### 阿里巴巴国际站采购需求（RFQ）接口多少钱？

每次调用 $0.06，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $3.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要阿里巴巴国际站账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是阿里巴巴国际站上的公开数据，不会用到你自己的阿里巴巴国际站账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 阿里巴巴国际站不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 阿里巴巴国际站的其他接口

- [阿里巴巴国际站采购需求详情](https://okdata.online/zh/apis/alibaba_intl/buying_requests/get/)：$0.0025/次
- [阿里巴巴国际站相关商品](https://okdata.online/zh/apis/alibaba_intl/products/related/)：$0.06/次 · 每页约 100 个商品
- [阿里巴巴国际站可定制商品](https://okdata.online/zh/apis/alibaba_intl/products/customizable/list/)：$0.06/次 · 每页约 120 个商品
- [阿里巴巴国际站以图搜货](https://okdata.online/zh/apis/alibaba_intl/products/search_by_image/)：$0.007/次 · 每页约 20 个商品
- [阿里巴巴国际站运费估算](https://okdata.online/zh/apis/alibaba_intl/products/shipping/get/)：$0.035/次
- [阿里巴巴国际站供应商搜索](https://okdata.online/zh/apis/alibaba_intl/suppliers/search/)：$0.035/次 · 每页约 20 条结果
- [阿里巴巴国际站类目供应商排行](https://okdata.online/zh/apis/alibaba_intl/suppliers/top/list/)：$0.06/次 · 每页约 20 条结果
- [阿里巴巴国际站供应商评价](https://okdata.online/zh/apis/alibaba_intl/suppliers/reviews/list/)：$0.045/次 · 每页约 20 条评价
- [阿里巴巴国际站供应商详情](https://okdata.online/zh/apis/alibaba_intl/suppliers/get/)：$0.0025/次
- [阿里巴巴国际站供应商商品](https://okdata.online/zh/apis/alibaba_intl/suppliers/products/list/)：$0.028/次 · 每页约 16 个商品
- [阿里巴巴国际站商品搜索](https://okdata.online/zh/apis/alibaba_intl/products/search/)：$0.005/次 · 每页约 48 个商品
- [阿里巴巴国际站商品详情](https://okdata.online/zh/apis/alibaba_intl/products/get/)：$0.0025/次
- [阿里巴巴国际站商品评价](https://okdata.online/zh/apis/alibaba_intl/products/reviews/list/)：$0.016/次 · 每页约 20 条评价
- [阿里巴巴国际站类目](https://okdata.online/zh/apis/alibaba_intl/categories/list/)：$0.007/次 · 每页约 50 条结果
- [阿里巴巴国际站类目商品](https://okdata.online/zh/apis/alibaba_intl/categories/products/list/)：$0.06/次 · 每页约 48 个商品
- [阿里巴巴国际站搜索联想词](https://okdata.online/zh/apis/alibaba_intl/keywords/related/)：$0.007/次 · 每页约 10 条结果
- [阿里巴巴国际站热门搜索](https://okdata.online/zh/apis/alibaba_intl/trends/list/)：$0.007/次 · 每页约 18 条榜单
