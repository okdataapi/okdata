# Tokopedia 商品评分分布 API

> Tokopedia 某个商品的评分汇总：平均分（满分 5）、评分数、带图评价数、各星级的数量，以及 Tokopedia 归纳评价用的话题（质量、包装、配送……），每个话题带提到它的评价数（tags）和单项得分（ext.topic_scores）。

网页版：https://okdata.online/zh/apis/tokopedia/products/review_summary/get/

- **接口**：`GET /v1/tokopedia/get/product_review_summary`
- **ID**：`tokopedia.get.product_review_summary`
- **价格**：$0.007/次
- **返回**：一个 ReviewSummary 对象（`data.item`）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品编号：tokopedia.search.products、tokopedia.list.shop_products 和 tokopedia.get.product 返回的 id。（例：`100520424370`） |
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
curl -G "https://api.okdata.online/v1/tokopedia/get/product_review_summary" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100520424370'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/tokopedia/get/product_review_summary",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100520424370"},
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
const url = new URL('https://api.okdata.online/v1/tokopedia/get/product_review_summary');
url.searchParams.set('id', "100520424370");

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
    "capability": "tokopedia.get.product_review_summary",
    "id": "100520424370"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Tokopedia 商品评分分布」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "100520424370",
      "url": null,
      "reviews": 100842,
      "rating": 4.7,
      "rating_max": 5,
      "positive": null,
      "positive_rate": null,
      "negative": null,
      "with_images": 18788,
      "with_videos": null,
      "score_counts": {
        "1": 1789,
        "2": 966,
        "3": 2830,
        "4": 10871,
        "5": 84386
      },
      "tags": {
        "Kualitas Barang": 37001,
        "Pengiriman": 3500
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "tokopedia.get.product_review_summary",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### Tokopedia 商品评分分布接口多少钱？

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要Tokopedia账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Tokopedia上的公开数据，不会用到你自己的Tokopedia账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Tokopedia不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Tokopedia的其他接口

- [Tokopedia 商品搜索](https://okdata.online/zh/apis/tokopedia/products/search/)：$0.022/次 · 每页约 20 个商品
- [Tokopedia 商品详情](https://okdata.online/zh/apis/tokopedia/products/get/)：$0.0025/次
- [Tokopedia 商品评价](https://okdata.online/zh/apis/tokopedia/products/reviews/list/)：$0.012/次 · 每页约 20 条评价
- [Tokopedia 店铺资料](https://okdata.online/zh/apis/tokopedia/shops/get/)：$0.0035/次
- [Tokopedia 店铺商品](https://okdata.online/zh/apis/tokopedia/shops/products/list/)：$0.022/次 · 每页约 20 个商品
- [Tokopedia 店铺评分](https://okdata.online/zh/apis/tokopedia/shops/ratings/get/)：$0.0035/次
- [Tokopedia 店铺货架](https://okdata.online/zh/apis/tokopedia/shops/showcases/list/)：$0.007/次 · 每页约 40 条结果
- [Tokopedia 类目](https://okdata.online/zh/apis/tokopedia/categories/list/)：$0.007/次 · 每页约 30 条结果
- [Tokopedia 今日促销](https://okdata.online/zh/apis/tokopedia/deals/list/)：$0.012/次 · 每页约 20 个商品
- [Tokopedia 类目商品](https://okdata.online/zh/apis/tokopedia/categories/products/list/)：$0.012/次 · 每页约 20 个商品
- [Tokopedia 相关商品](https://okdata.online/zh/apis/tokopedia/products/related/)：$0.007/次 · 每页约 12 个商品
- [Tokopedia 商品规格](https://okdata.online/zh/apis/tokopedia/products/skus/list/)：$0.0025/次 · 每页约 10 条结果
- [Tokopedia 店铺商品评价](https://okdata.online/zh/apis/tokopedia/shops/reviews/list/)：$0.009/次 · 每页约 20 条评价
- [Tokopedia 店铺搜索](https://okdata.online/zh/apis/tokopedia/shops/search/)：$0.005/次 · 每页约 10 条结果
- [Tokopedia 搜索联想词](https://okdata.online/zh/apis/tokopedia/suggestions/list/)：$0.007/次 · 每页约 10 条榜单
