# 得物商品搜索 API

> 按关键词、货号或品牌（中文或英文）搜得物的商品，每页 20 件，一次搜索最多约 1,200 件，结果来自得物国际站（POIZON）：商品 ID（国际站自己的编号，不是国内得物的 SPU ID）、英文标题、链接、主图、各尺码中的最低价（韩元，KRW）和站上显示的已售件数（数量大时为约数）；ext 里有货号、品牌及品牌 ID、类目及类目路径和发售日期。可按站内默认、销量、最新发售或价格排序。没有匹配的词也会返回其他商品。把 ID 传给 dewu.get.product_sizes 可查每个尺码的价格，以及可传给 dewu.get.product 查人民币价格的 SPU ID。

网页版：https://okdata.online/zh/apis/dewu/products/search/

- **接口**：`GET /v1/dewu/search/products`
- **ID**：`dewu.search.products`
- **价格**：$0.022/次 · 每页约 20 个商品
- **返回**：一页约 20 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.022，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $1.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 搜索词、货号（如 DD1391-100）或品牌，1 到 120 个字符，中文或英文均可。（例：`空军一号`） |
| `sort` | string: recommended / best_selling / newest / price_asc / price_desc | 否 | `recommended` | 排序：recommended（默认，站内自己的排序）、best_selling 销量最高在前、newest 最新发售在前、price_asc 最便宜在前或 price_desc 最贵在前。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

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
curl -G "https://api.okdata.online/v1/dewu/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=空军一号'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dewu/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "空军一号"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/dewu/search/products');
url.searchParams.set('query', "空军一号");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "dewu.search.products",
    "query": "空军一号"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「得物商品搜索」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "60914373",
        "url": "https://kr.poizon.com/product/nike-air-force-1-low-time-capsule-pack-60914373",
        "title": "Nike Air Force 1 Low Time Capsule Pack",
        "price": 618217,
        "original_price": null,
        "currency": "KRW",
        "sold": 6100,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn-img.poizonapp.com/pro-img/origin-img/20251206/ae737c1109c647c38dbf70bd699077b4.jpg"
        ],
        "shop": {
          "id": null,
          "name": null,
          "url": null
        },
        "ext": {
          "article_number": "CT1620-100",
          "brand": "Nike",
          "brand_id": "144",
          "category": "Skate Shoes",
          "category_path": [
            "Shoes",
            "Trendy Sneakers & Casual Shoes",
            "Skate Shoes"
          ],
          "released_at": "2019-08-15"
        }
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
    "capability": "dewu.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### 得物商品搜索接口多少钱？

每次调用 $0.022，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $1.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.022 的调用。

### 需要得物账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是得物上的公开数据，不会用到你自己的得物账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 得物不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 得物的其他接口

- [得物商品价格概要](https://okdata.online/zh/apis/dewu/products/get/)：$0.012/次
- [得物商品详情和各尺码价格](https://okdata.online/zh/apis/dewu/products/sizes/get/)：$0.0025/次
