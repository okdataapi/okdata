# Walmart 商品评价概览 API

> Walmart.com 商品的评分汇总：平均分、评分数和文字评价数，以及各星级所占百分比（整数）。仅限美国站。

网页版：https://okdata.online/zh/apis/walmart/products/review_summary/get/

- **接口**：`GET /v1/walmart/get/product_review_summary`
- **ID**：`walmart.get.product_review_summary`
- **价格**：$0.0035/次
- **返回**：一个 ReviewSummary 对象（`data.item`）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | Walmart.com 商品链接（…/ip/<id>），或数字商品 ID。（例：`https://www.walmart.com/ip/20291306172`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [ReviewSummary](https://okdata.online/zh/docs/objects/review_summary/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID：1688 是商品（offer）ID，京东是 SKU ID，小红书是商品 ID。 |
| `url` | string \| null | 商品页面。 |
| `reviews` | integer \| null | 评价总数，以商城的统计为准。商城只给约数时（京东写“200万+”），取去掉加号后的数，即至少这么多。 |
| `rating` | number \| null | 平均分，满分见 rating_max。 |
| `rating_max` | number \| null | 满分。 |
| `positive` | integer \| null | 商城算作好评的评价数。 |
| `positive_rate` | number \| null | 好评率，0 到 1，以商城算出的为准。 |
| `negative` | integer \| null | 商城算作差评的评价数。 |
| `with_images` | integer \| null | 带图的评价数。 |
| `with_videos` | integer \| null | 带视频的评价数。 |
| `score_counts` | object \| null | 各分数的评价数，从 1 分到满分（商城给出时）。 |
| `tags` | object \| null | 商城概括评价用的标签，以及各有多少条评价带这个标签。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/walmart/get/product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.walmart.com/ip/20291306172'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/walmart/get/product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.walmart.com/ip/20291306172"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/walmart/get/product_review_summary');
url.searchParams.set('url', "https://www.walmart.com/ip/20291306172");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "walmart.get.product_review_summary",
    "url": "https://www.walmart.com/ip/20291306172"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Walmart 商品评价概览」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "100012043978",
      "url": "https://item.jd.com/100012043978.html",
      "reviews": 2000000,
      "rating": 5,
      "rating_max": 5,
      "positive": 1000000,
      "positive_rate": 0.99,
      "negative": 2000,
      "with_images": 200000,
      "with_videos": 20000,
      "score_counts": {
        "1": 0,
        "2": 0,
        "3": 0,
        "4": 15,
        "5": 241
      },
      "tags": {
        "很好用": 17,
        "质量不错": 9
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "walmart.get.product_review_summary",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### Walmart 商品评价概览接口多少钱？

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要Walmart 沃尔玛账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Walmart 沃尔玛上的公开数据，不会用到你自己的Walmart 沃尔玛账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Walmart 沃尔玛不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Walmart 沃尔玛的其他接口

- [Walmart 商品搜索](https://okdata.online/zh/apis/walmart/products/search/)：$0.0035/次 · 每页约 20 个商品
- [Walmart 商品详情](https://okdata.online/zh/apis/walmart/products/get/)：$0.0035/次
- [Walmart 类目](https://okdata.online/zh/apis/walmart/categories/list/)：$0.0025/次 · 每页约 40 条结果
- [Walmart 类目商品](https://okdata.online/zh/apis/walmart/categories/products/list/)：$0.0035/次 · 每页约 40 个商品
- [Walmart 畅销榜](https://okdata.online/zh/apis/walmart/products/bestsellers/list/)：$0.0035/次 · 每页约 40 个商品
- [Walmart 商品卖家报价](https://okdata.online/zh/apis/walmart/products/offers/list/)：$0.12/次 · 每页约 10 条结果
- [Walmart 搜索联想词](https://okdata.online/zh/apis/walmart/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [Walmart 卖家资料](https://okdata.online/zh/apis/walmart/sellers/get/)：$0.005/次
- [Walmart 卖家在售商品](https://okdata.online/zh/apis/walmart/sellers/products/list/)：$0.0035/次 · 每页约 40 个商品
