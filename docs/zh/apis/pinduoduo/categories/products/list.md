# 拼多多类目商品 API

> 某个类目下的商品，每页 20 个：标题、链接、拼单价（元）、划线价、商品图和店铺名；ext 里有单买价、券后价（有券时）、原样的销量标签（多半是全店的销量，所以不当作这个商品的销量）、店铺的描述、物流、服务三项评级（高、中或低）、店铺编码和商品自己的类目 ID。可按综合（默认）、销量或价格从低到高排序。类目树里的第三级类目只有一页 20 个，按平台的顺序，没有店铺信息。

网页版：https://okdata.online/zh/apis/pinduoduo/categories/products/list/

- **接口**：`GET /v1/pinduoduo/list/category_products`
- **ID**：`pinduoduo.list.category_products`
- **价格**：$0.012/次 · 每页约 20 个商品
- **返回**：一页约 20 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.012，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category_id` | string | 是 |  | 类目：pinduoduo.list.categories 里任意一级的 ID（9975 是食品），或 pinduoduo.list.selection_categories 里的 ID（-1 是精选）。只能是整数；两个列表里都没有的 ID 返回空页。（例：`9975`） |
| `sort` | string: relevance / popular / price_asc | 否 | `relevance` | 综合排序（默认）、销量从高到低，或价格从低到高。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/pinduoduo/list/category_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category_id=9975'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/list/category_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category_id": "9975"},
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/list/category_products');
url.searchParams.set('category_id', "9975");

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
    "capability": "pinduoduo.list.category_products",
    "category_id": "9975"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「拼多多类目商品」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1019823380561",
        "url": "https://mobile.yangkeduo.com/goods.html?goods_id=1019823380561",
        "title": "合味道标准杯方便面多口味海鲜风味桶装",
        "price": 14,
        "original_price": 16.9,
        "currency": "CNY",
        "sold": 278000,
        "rating": null,
        "reviews": null,
        "images": [
          "https://img.pddpic.com/gaudit-image/example.jpeg"
        ],
        "shop": {
          "id": null,
          "name": null,
          "url": null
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
    "capability": "pinduoduo.list.category_products",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### 拼多多类目商品接口多少钱？

每次调用 $0.012，返回一页，约 20 个商品。抓 1,000 个商品大约要 50 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.012 的调用。

### 需要拼多多账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是拼多多上的公开数据，不会用到你自己的拼多多账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 拼多多不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 拼多多的其他接口

- [拼多多百亿补贴商品](https://okdata.online/zh/apis/pinduoduo/subsidy/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多百亿补贴判定](https://okdata.online/zh/apis/pinduoduo/subsidy/checks/list/)：$0.012/次 · 每页约 2 个商品
- [拼多多限时秒杀商品](https://okdata.online/zh/apis/pinduoduo/flash_sales/products/list/)：$0.06/次 · 每页约 18 个商品
- [拼多多频道栏目](https://okdata.online/zh/apis/pinduoduo/channels/list/)：$0.007/次 · 每页约 320 条结果
- [拼多多频道栏目商品](https://okdata.online/zh/apis/pinduoduo/channels/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多直播间榜](https://okdata.online/zh/apis/pinduoduo/live/rooms/list/)：$0.06/次 · 每页约 16 条结果
- [拼多多选品分类](https://okdata.online/zh/apis/pinduoduo/categories/selection/list/)：$0.007/次 · 每页约 218 条结果
- [拼多多商品搜索](https://okdata.online/zh/apis/pinduoduo/products/search/)：$0.012/次 · 每页约 20 个商品
- [拼多多搜索联想词](https://okdata.online/zh/apis/pinduoduo/keywords/related/)：$0.007/次 · 每页约 20 条结果
- [拼多多热搜词](https://okdata.online/zh/apis/pinduoduo/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [拼多多商品类目树](https://okdata.online/zh/apis/pinduoduo/categories/list/)：$0.007/次 · 每页约 588 条结果
- [拼多多首页推荐](https://okdata.online/zh/apis/pinduoduo/home/products/list/)：$0.022/次 · 每页约 20 个商品
- [拼多多商品评价](https://okdata.online/zh/apis/pinduoduo/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [拼多多店铺详情](https://okdata.online/zh/apis/pinduoduo/shops/get/)：$0.012/次
- [拼多多店铺商品](https://okdata.online/zh/apis/pinduoduo/shops/products/list/)：$0.012/次 · 每页约 20 个商品
