# Trendyol 类目榜前 100 API

> Trendyol 某个类目的前 100 名商品，每页 20 个，共 5 页：畅销榜（默认）、浏览最多、收藏最多或评价最多。每个商品有榜上名次（ext.rank）、标题、售价（里拉）及打折时的原价、星级、评价数、品牌、卖家 ID、全部图片、是否有货和配送标记；名次在上升的商品 ext.badges 里有 rank_increased。

网页版：https://okdata.online/zh/apis/trendyol/categories/rankings/list/

- **接口**：`GET /v1/trendyol/list/category_rankings`
- **ID**：`trendyol.list.category_rankings`
- **价格**：$0.009/次 · 每页约 20 个商品
- **返回**：一页约 20 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.009，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $0.45。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category_id` | string | 是 |  | 类目 ID：trendyol.list.search_filters 的类目行，或 trendyol.get.product 的 ext.web_category_id。（例：`164462`） |
| `board` | string: best_seller / most_viewed / most_saved / most_rated | 否 | `best_seller` | 哪个榜：畅销 best_seller（默认）、浏览最多 most_viewed、收藏最多 most_saved 或评价最多 most_rated。 |
| `gender` | string: women / men | 否 |  | 女款还是男款的榜，只在分男女的类目（服装、鞋）起作用；不填为女款。 |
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
curl -G "https://api.okdata.online/v1/trendyol/list/category_rankings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category_id=164462'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/list/category_rankings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category_id": "164462"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/list/category_rankings');
url.searchParams.set('category_id', "164462");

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
    "capability": "trendyol.list.category_rankings",
    "category_id": "164462"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Trendyol 类目榜前 100」看价格区间和销量前五的商品，附链接。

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
    "capability": "trendyol.list.category_rankings",
    "result_status": "complete",
    "billing": {
      "amount": "0.009",
      "currency": "USD",
      "balance_after": "9.991"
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

### Trendyol 类目榜前 100接口多少钱？

每次调用 $0.009，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $0.45。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.009 的调用。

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
- [Trendyol 类目和品牌商品](https://okdata.online/zh/apis/trendyol/categories/products/list/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 热搜词](https://okdata.online/zh/apis/trendyol/keywords/trending/)：$0.007/次 · 每页约 10 条榜单
- [Trendyol 买了又买](https://okdata.online/zh/apis/trendyol/products/bought_together/list/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺商品评价](https://okdata.online/zh/apis/trendyol/shops/product_reviews/list/)：$0.007/次 · 每页约 20 条评价
- [Trendyol 类目](https://okdata.online/zh/apis/trendyol/categories/list/)：$0.007/次 · 每页约 19 条结果
- [Trendyol 每日价格走势](https://okdata.online/zh/apis/trendyol/products/prices/history/)：$0.035/次
- [Trendyol 商品问答](https://okdata.online/zh/apis/trendyol/products/questions/list/)：$0.012/次 · 每页约 20 条结果
- [Trendyol 相似商品](https://okdata.online/zh/apis/trendyol/products/related/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺服务评价](https://okdata.online/zh/apis/trendyol/shops/reviews/list/)：$0.007/次 · 每页约 20 条评价
