# Trendyol 类目和品牌商品 API

> Trendyol 某个类目、某个品牌或某类目下某品牌的商品，每页 36 个，默认畅销在前：标题、售价和原价（里拉）、星级、评价数、品牌、全部图片、是否有货和配送标记。ID 来自 trendyol.list.search_filters（类目或品牌行）或 trendyol.get.product（ext.web_category_id、ext.web_brand_id）；category_id 和 brand 给一个或都给。

网页版：https://okdata.online/zh/apis/trendyol/categories/products/list/

- **接口**：`GET /v1/trendyol/list/category_products`
- **ID**：`trendyol.list.category_products`
- **价格**：$0.022/次 · 每页约 36 个商品
- **返回**：一页约 36 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.022，返回一页，约 36 个商品。抓 1,000 个商品大约要 28 次调用，合计 $0.616。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category_id` | string | 否 |  | 类目 ID，来自 trendyol.list.search_filters 的类目行。（例：`164462`） |
| `brand` | string | 否 |  | 品牌 ID，来自 trendyol.list.search_filters 的品牌行。（例：`101470`） |
| `price_min` | string | 否 |  | 最低价（土耳其里拉）。（例：`1000`） |
| `price_max` | string | 否 |  | 最高价（土耳其里拉）。（例：`5000`） |
| `sort` | string: best_seller / default / most_rated / price_asc / price_desc / newest | 否 | `best_seller` | 排序：销量 best_seller（默认）、Trendyol 默认排序 default、评价数 most_rated、价格升序 price_asc、价格降序 price_desc、最新 newest。 |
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
curl "https://api.okdata.online/v1/trendyol/list/category_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/list/category_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/trendyol/list/category_products');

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
    "capability": "trendyol.list.category_products"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Trendyol 类目和品牌商品」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "33126417",
        "url": "https://www.trendyol.com/p-33126417",
        "title": "Kmx-3608 El Mikseri",
        "price": 597.35,
        "original_price": 699,
        "currency": "TRY",
        "sold": null,
        "rating": 4.29,
        "reviews": 16851,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "1271389",
          "name": "TREND FIRSAT",
          "url": "https://www.trendyol.com/sr?mid=1271389"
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
    "capability": "trendyol.list.category_products",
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

### Trendyol 类目和品牌商品接口多少钱？

每次调用 $0.022，返回一页，约 36 个商品。抓 1,000 个商品大约要 28 次调用，合计 $0.616。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.022 的调用。

### 需要Trendyol账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Trendyol上的公开数据，不会用到你自己的Trendyol账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Trendyol不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Trendyol的其他接口

- [Trendyol 商品搜索](https://okdata.online/zh/apis/trendyol/products/search/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 商品详情](https://okdata.online/zh/apis/trendyol/products/get/)：$0.0025/次
- [Trendyol 商品各卖家报价](https://okdata.online/zh/apis/trendyol/products/offers/list/)：$0.0025/次 · 每页约 30 个商品
- [Trendyol 商品评价](https://okdata.online/zh/apis/trendyol/products/reviews/list/)：$0.022/次 · 每页约 30 条评价
- [Trendyol 搜索筛选项](https://okdata.online/zh/apis/trendyol/filters/list/)：$0.007/次 · 每页约 200 条结果
- [Trendyol 店铺资料](https://okdata.online/zh/apis/trendyol/shops/get/)：$0.009/次
- [Trendyol 店铺商品](https://okdata.online/zh/apis/trendyol/shops/products/list/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 热搜词](https://okdata.online/zh/apis/trendyol/keywords/trending/)：$0.007/次 · 每页约 10 条榜单
- [Trendyol 买了又买](https://okdata.online/zh/apis/trendyol/products/bought_together/list/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 类目榜前 100](https://okdata.online/zh/apis/trendyol/categories/rankings/list/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺商品评价](https://okdata.online/zh/apis/trendyol/shops/product_reviews/list/)：$0.007/次 · 每页约 20 条评价
- [Trendyol 类目](https://okdata.online/zh/apis/trendyol/categories/list/)：$0.007/次 · 每页约 19 条结果
- [Trendyol 每日价格走势](https://okdata.online/zh/apis/trendyol/products/prices/history/)：$0.035/次
- [Trendyol 商品问答](https://okdata.online/zh/apis/trendyol/products/questions/list/)：$0.012/次 · 每页约 20 条结果
- [Trendyol 相似商品](https://okdata.online/zh/apis/trendyol/products/related/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺服务评价](https://okdata.online/zh/apis/trendyol/shops/reviews/list/)：$0.007/次 · 每页约 20 条评价
