# 转转官方验商品搜索 API

> 按关键词搜转转官方验的二手商品，每页 16 条：标题、链接、平台优惠后价和标价、成色（95新等）、主要参数和标签、图片、机型 ID 和是否已售；可按类目、成色和价格筛选，按价格排序。单个商品和验机报告用 zhuanzhuan.get.product。

网页版：https://okdata.online/zh/apis/zhuanzhuan/products/search/

- **接口**：`GET /v1/zhuanzhuan/search/products`
- **ID**：`zhuanzhuan.search.products`
- **价格**：$0.06/次 · 每页约 16 个商品
- **返回**：一页约 16 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.06，返回一页，约 16 个商品。抓 1,000 个商品大约要 63 次调用，合计 $3.78。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 搜索词，如 iPhone 15 Pro、MacBook、Switch，最多 80 个字。（例：`iPhone 15 Pro`） |
| `category_id` | string | 否 |  | 类目 ID，如 101 为手机、119 为平板：商品的 category_id。（例：`101`） |
| `condition` | string: 99 / 95 / 90 / 80 / 70 | 否 |  | 成色：99 为 99新，依次到 70 为 7成新；不填为全部成色。游戏机等按 A/B 分级的类目没有成色，带这个参数会搜不到。 |
| `price_min` | string | 否 |  | 最低价（元，优惠后价），含。（例：`2000`） |
| `price_max` | string | 否 |  | 最高价（元，优惠后价），含。（例：`4000`） |
| `sort` | string: default / price_asc / price_desc | 否 | `default` | 综合排序（默认），或按价格从低到高、从高到低。 |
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
curl -G "https://api.okdata.online/v1/zhuanzhuan/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=iPhone 15 Pro'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "iPhone 15 Pro"},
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
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/search/products');
url.searchParams.set('query', "iPhone 15 Pro");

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
    "capability": "zhuanzhuan.search.products",
    "query": "iPhone 15 Pro"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「转转官方验商品搜索」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2134947309816189953",
        "url": "https://m.zhuanzhuan.com/u/streamline_detail/new-goods-detail?infoId=2134947309816189953",
        "title": "95新 iPhone 15 Pro 128G 黑色钛金属 国行 全网通",
        "price": 3208,
        "original_price": 3348,
        "currency": "CNY",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "1526102172100465664",
          "name": "九**一",
          "url": "https://act.zhuanzhuan.com/platform/zz-platform-pages/profilePage?userUid=1526102172100465664"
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
    "capability": "zhuanzhuan.search.products",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### 转转官方验商品搜索接口多少钱？

每次调用 $0.06，返回一页，约 16 个商品。抓 1,000 个商品大约要 63 次调用，合计 $3.78。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要转转账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是转转上的公开数据，不会用到你自己的转转账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 转转不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 转转的其他接口

- [转转商品详情和验机报告](https://okdata.online/zh/apis/zhuanzhuan/products/get/)：$0.035/次
- [转转卖家主页](https://okdata.online/zh/apis/zhuanzhuan/sellers/get/)：$0.012/次
- [转转卖家在售商品](https://okdata.online/zh/apis/zhuanzhuan/sellers/products/list/)：$0.06/次 · 每页约 16 个商品
- [转转回收机型搜索](https://okdata.online/zh/apis/zhuanzhuan/models/search/)：$0.06/次 · 每页约 50 条结果
- [转转机型二手行情](https://okdata.online/zh/apis/zhuanzhuan/models/prices/history/)：$0.035/次 · 每页约 2 条结果
- [转转机型买家评价](https://okdata.online/zh/apis/zhuanzhuan/models/reviews/list/)：$0.035/次 · 每页约 23 条评价
- [转转黄金回收价](https://okdata.online/zh/apis/zhuanzhuan/gold/price/get/)：$0.035/次
- [转转搜索热词](https://okdata.online/zh/apis/zhuanzhuan/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [转转机型成交记录](https://okdata.online/zh/apis/zhuanzhuan/models/deals/list/)：$0.06/次 · 每页约 40 条结果
- [转转机型验机记录](https://okdata.online/zh/apis/zhuanzhuan/models/inspections/list/)：$0.06/次 · 每页约 40 条结果
- [转转回收成交记录](https://okdata.online/zh/apis/zhuanzhuan/trade_in/deals/list/)：$0.06/次 · 每页约 10 条结果
- [转转回收行情](https://okdata.online/zh/apis/zhuanzhuan/trade_in/market/list/)：$0.06/次 · 每页约 20 条结果
- [转转回收价目表](https://okdata.online/zh/apis/zhuanzhuan/trade_in/prices/list/)：$0.06/次 · 每页约 4000 条结果
- [转转机型回收参考价](https://okdata.online/zh/apis/zhuanzhuan/trade_in/quote/get/)：$0.035/次
- [转转回收热门机型榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/models/trending/)：$0.06/次 · 每页约 10 条结果
- [转转回收瑕疵影响榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/defects/list/)：$0.06/次 · 每页约 8 条结果
- [转转热销机型榜](https://okdata.online/zh/apis/zhuanzhuan/bestsellers/list/)：$0.06/次 · 每页约 20 条结果
- [转转新上架商品](https://okdata.online/zh/apis/zhuanzhuan/products/new/list/)：$0.06/次 · 每页约 10 个商品
- [转转同款在售](https://okdata.online/zh/apis/zhuanzhuan/products/offers/list/)：$0.06/次 · 每页约 10 个商品
- [转转品类、品牌和机型](https://okdata.online/zh/apis/zhuanzhuan/categories/list/)：$0.007/次 · 每页约 100 条结果
