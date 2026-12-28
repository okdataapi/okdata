# 得物商品详情和各尺码价格 API

> 按 dewu.search.products 返回的 ID 或 poizon.com 链接取得物国际站（POIZON）上的一件商品：英文标题、链接、全部图片、各尺码中的最低价（韩元，KRW），以及站上显示时的评分（满分 5）和评价数；ext.sizes 是每个尺码（或其他选项）：它在国内得物的 SKU ID、韩元价格、现在能否购买、标签（如 Selling out 快卖完）和配送选项（几天到、多少钱），现在买不了的没有价格。ext 里还有各尺码中的最高价、货号、品牌、类目、发售日期、适用性别、收藏人数、站上的选码建议、规格参数、其他配色的 ID、介绍图片，以及这件商品在国内得物的 SPU ID（spu_id），传给 dewu.get.product 可查人民币价格。

网页版：https://okdata.online/zh/apis/dewu/products/sizes/get/

- **接口**：`GET /v1/dewu/get/product_sizes`
- **ID**：`dewu.get.product_sizes`
- **价格**：$0.0025/次
- **返回**：一个 Product 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 得物国际站（POIZON）的商品 ID，即 dewu.search.products 返回的 ID（不是国内得物的 SPU ID）。id 和 url 二选一。（例：`60400827`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://kr.poizon.com/product/60400827`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Product](https://okdata.online/zh/docs/objects/product/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 商品在商城里的 ID。 |
| `url` | string | 商品页面。 |
| `title` | string | 商品标题。 |
| `price` | number \| null | 现价（最低规格），单位见 currency。 |
| `original_price` | number \| null | 折前原价（有的话）。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `sold` | integer \| null | 销量，以商城显示为准。 |
| `rating` | number \| null | 平均星级，0 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `images` | string[] \| null | 商品图片地址。 |
| `shop` | ShopRef | 卖家店铺。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/dewu/get/product_sizes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=60400827'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dewu/get/product_sizes",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "60400827"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/dewu/get/product_sizes');
url.searchParams.set('id', "60400827");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "dewu.get.product_sizes",
    "id": "60400827"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「得物商品详情和各尺码价格」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "60400827",
      "url": "https://kr.poizon.com/product/60400827",
      "title": "Nike Air Force 1 Low Gore Tex Triple White",
      "price": 163900,
      "original_price": null,
      "currency": "KRW",
      "sold": null,
      "rating": null,
      "reviews": null,
      "images": [
        "https://cdn.poizon.com/pro-img/origin-img/20251206/f421158129854f0d9977a4f38eca68e9.jpg"
      ],
      "shop": {
        "id": null,
        "name": null,
        "url": null
      },
      "ext": {
        "article_number": "DJ7968-100",
        "brand": "Nike",
        "brand_id": "144",
        "category": "Sneakers",
        "released_at": "2021-02-01",
        "spu_id": "1456074",
        "highest_price": 396000,
        "in_stock": true,
        "gender": "unisex",
        "favorites": 13000,
        "size_advice": "Runs big, consider 0.5 size down.",
        "specs": [
          {
            "name": "Upper Material",
            "value": "Synthetic Leather"
          }
        ],
        "sizes": [
          {
            "sku_id": "602836543",
            "options": [
              {
                "name": "Size",
                "value": "265"
              }
            ],
            "price": 167200,
            "in_stock": true,
            "labels": [],
            "delivery": [
              {
                "type": "Local",
                "min_days": 7,
                "max_days": 10,
                "price": 167200
              }
            ]
          },
          {
            "sku_id": "602836550",
            "options": [
              {
                "name": "Size",
                "value": "310"
              }
            ],
            "price": 396000,
            "in_stock": true,
            "labels": [
              "Selling out"
            ],
            "delivery": [
              {
                "type": "Local",
                "min_days": 7,
                "max_days": 10,
                "price": 396000
              }
            ]
          }
        ]
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dewu.get.product_sizes",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### 得物商品详情和各尺码价格接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要得物账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是得物上的公开数据，不会用到你自己的得物账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 得物不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 得物的其他接口

- [得物商品价格概要](https://okdata.online/zh/apis/dewu/products/get/)：$0.012/次
- [得物商品搜索](https://okdata.online/zh/apis/dewu/products/search/)：$0.022/次 · 每页约 20 个商品
