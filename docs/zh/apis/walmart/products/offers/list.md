# Walmart 商品卖家报价 API

> Walmart.com 上一件商品的全部卖家报价，一次返回：价格和币种、成色（ext.condition，是 Walmart 页面上的原词，目前见过 New 和 Open Box）、是否有货（ext.in_stock），以及 Walmart 附带显示的说明，如 90 天免费退货（ext.note）。id 是卖家 ID；ext.seller_name 和 ext.seller_url 是卖家名称和它在 Walmart 的卖家页，Walmart 显示时才有。商品可用 walmart.products.search 查找。

网页版：https://okdata.online/zh/apis/walmart/products/offers/list/

- **接口**：`GET /v1/walmart/list/product_offers`
- **ID**：`walmart.list.product_offers`
- **价格**：$0.12/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，Sku 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.12，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $12.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | Walmart.com 商品链接（…/ip/<id>）。（例：`https://www.walmart.com/ip/20665210020`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Sku](https://okdata.online/zh/docs/objects/sku/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 规格（SKU）ID。 |
| `product_id` | string | 商品 ID。 |
| `name` | string | 构成这个规格的选项。 |
| `price` | number \| null | 这个规格的价格，单位见 currency。 |
| `original_price` | number \| null | 折前价（不同的话）。 |
| `currency` | string | ISO 4217 货币代码。 |
| `image_url` | string \| null | 这个选项的图片。 |
| `stock` | integer \| null | 库存（显示的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/walmart/list/product_offers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.walmart.com/ip/20665210020'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/walmart/list/product_offers",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.walmart.com/ip/20665210020"},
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
const url = new URL('https://api.okdata.online/v1/walmart/list/product_offers');
url.searchParams.set('url', "https://www.walmart.com/ip/20665210020");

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
    "capability": "walmart.list.product_offers",
    "url": "https://www.walmart.com/ip/20665210020"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Walmart 商品卖家报价」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3615776343305986",
        "product_id": "3750620912119054828",
        "name": "颜色: 黑色",
        "price": 17.9,
        "original_price": null,
        "currency": "CNY",
        "image_url": null,
        "stock": null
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
    "capability": "walmart.list.product_offers",
    "result_status": "complete",
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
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

### Walmart 商品卖家报价接口多少钱？

每次调用 $0.12，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $12.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.12 的调用。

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
- [Walmart 搜索联想词](https://okdata.online/zh/apis/walmart/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [Walmart 商品评价概览](https://okdata.online/zh/apis/walmart/products/review_summary/get/)：$0.0035/次
- [Walmart 卖家资料](https://okdata.online/zh/apis/walmart/sellers/get/)：$0.005/次
- [Walmart 卖家在售商品](https://okdata.online/zh/apis/walmart/sellers/products/list/)：$0.0035/次 · 每页约 40 个商品
