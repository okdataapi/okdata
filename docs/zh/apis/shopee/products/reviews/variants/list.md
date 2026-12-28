# Shopee 各规格评价数 API

> Shopee 商品的评价在各规格上的分布，按 Shopee 评价筛选里的计数：每个选项一行（ext.variant，如 {"顏色": "黑色"}，用店铺自己的写法）；商品有两组选项时，每种组合也各一行；reviews 是评价数，ext.image_url 是选项图片。Shopee 的这些计数加起来不一定等于商品的评价总数。仅限 Shopee 台湾、印尼和泰国站。

网页版：https://okdata.online/zh/apis/shopee/products/reviews/variants/list/

- **接口**：`GET /v1/shopee/list/review_counts_by_variant`
- **ID**：`shopee.list.review_counts_by_variant`
- **价格**：$0.075/次 · 每页约 200 条结果
- **返回**：一页约 200 条结果（`data.items`，ReviewSummary 对象）
- **状态**：预览
- **适合**：选品定价、口碑分析

## 价格

每次调用 $0.075，返回一页，约 200 条结果。抓 1,000 条结果大约要 5 次调用，合计 $0.375。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | shopee.tw、shopee.co.id 或 shopee.co.th 的商品链接，里面要有店铺 ID 和商品 ID（i.<店铺>.<商品> 或 /product/<店铺>/<商品>）。（例：`https://shopee.tw/product/1491451549/43752189301`） |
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
curl -G "https://api.okdata.online/v1/shopee/list/review_counts_by_variant" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://shopee.tw/product/1491451549/43752189301'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/list/review_counts_by_variant",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://shopee.tw/product/1491451549/43752189301"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/shopee/list/review_counts_by_variant');
url.searchParams.set('url', "https://shopee.tw/product/1491451549/43752189301");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "shopee.list.review_counts_by_variant",
    "url": "https://shopee.tw/product/1491451549/43752189301"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Shopee 各规格评价数」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "product_id": "43752189301",
        "url": "https://shopee.tw/product/1491451549/43752189301",
        "reviews": 303,
        "rating": null,
        "rating_max": null,
        "positive": null,
        "positive_rate": null,
        "negative": null,
        "with_images": null,
        "with_videos": null,
        "score_counts": null,
        "tags": null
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
    "capability": "shopee.list.review_counts_by_variant",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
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

### Shopee 各规格评价数接口多少钱？

每次调用 $0.075，返回一页，约 200 条结果。抓 1,000 条结果大约要 5 次调用，合计 $0.375。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.075 的调用。

### 需要Shopee 虾皮账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Shopee 虾皮上的公开数据，不会用到你自己的Shopee 虾皮账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Shopee 虾皮不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Shopee 虾皮的其他接口

- [Shopee 商品搜索](https://okdata.online/zh/apis/shopee/products/search/)：$0.016/次 · 每页约 20 个商品
- [Shopee 商品详情](https://okdata.online/zh/apis/shopee/products/get/)：$0.0035/次
- [Shopee 商品评价](https://okdata.online/zh/apis/shopee/products/reviews/list/)：$0.035/次 · 每页约 20 条评价
- [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/)：$0.0025/次
- [Shopee 店铺商品](https://okdata.online/zh/apis/shopee/shops/products/list/)：$0.0035/次 · 每页约 20 个商品
- [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/)：$0.0025/次 · 每页约 35 条榜单
- [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/)：$0.075/次 · 每页约 50 条结果
- [Shopee 搜索联想词](https://okdata.online/zh/apis/shopee/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [Shopee 限时抢购](https://okdata.online/zh/apis/shopee/flash_sales/list/)：$0.035/次 · 每页约 16 个商品
- [Shopee 官方店名录（Shopee Mall）](https://okdata.online/zh/apis/shopee/shops/official/list/)：$0.06/次 · 每页约 100 条结果
