# Shopee 官方店名录（Shopee Mall） API

> Shopee 某个站点的官方店名录（Shopee Mall），每页最多 100 家，按 Shopee 的顺序（品牌首字母；某页不足 100 家不代表已到最后）：店铺 ID 和链接、店铺的 Shopee 账号名（name），ext 里有店铺列在哪些品牌名下（一家店有多个品牌时合为一行）和该站点官方店总数（ext.total_shops）。要看店铺评分、粉丝数和商品，把 ID 连同同一个 country 传给 shopee.shops.get 或 shopee.shops.products.list。

网页版：https://okdata.online/zh/apis/shopee/shops/official/list/

- **接口**：`GET /v1/shopee/list/official_shops`
- **ID**：`shopee.list.official_shops`
- **价格**：$0.06/次 · 每页约 100 条结果
- **返回**：一页约 100 条结果（`data.items`，Shop 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.06，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `country` | string: sg / id / tw / th / my / ph / vn / br / mx | 否 | `sg` | Shopee 站点：sg（新加坡，默认）、id、tw、th、my、ph、vn、br 或 mx。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Shop](https://okdata.online/zh/docs/objects/shop/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 店铺或供应商 ID：淘宝是卖家 ID，1688 是会员 ID（b2b-…）。 |
| `url` | string \| null | 店铺页面。 |
| `name` | string | 店铺名或公司名。 |
| `logo_url` | string \| null | 店铺 logo。 |
| `location` | string \| null | 所在地，以商城显示为准。 |
| `followers` | integer \| null | 关注或收藏店铺的人数。 |
| `ratings` | object \| null | 商城给店铺的各项评分，按显示的名称，数值（5.0、4.7）。 |
| `tags` | string[] \| null | 商城给店铺的标签：工厂、旗舰店、入驻年限、服务等。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/shopee/list/official_shops" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/list/official_shops",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/shopee/list/official_shops');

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
    "capability": "shopee.list.official_shops"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Shopee 官方店名录（Shopee Mall）」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "b2b-2222843280068b7e78",
        "url": "https://shop425752538.taobao.com",
        "name": "徐州朗安玻璃制品有限公司",
        "logo_url": null,
        "location": "江苏 铜山县",
        "followers": 67063,
        "ratings": {
          "综合体验": 4.7
        },
        "tags": [
          "源头工厂"
        ]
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
    "capability": "shopee.list.official_shops",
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

### Shopee 官方店名录（Shopee Mall）接口多少钱？

每次调用 $0.06，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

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
- [Shopee 各规格评价数](https://okdata.online/zh/apis/shopee/products/reviews/variants/list/)：$0.075/次 · 每页约 200 条结果
- [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/)：$0.075/次 · 每页约 50 条结果
- [Shopee 搜索联想词](https://okdata.online/zh/apis/shopee/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [Shopee 限时抢购](https://okdata.online/zh/apis/shopee/flash_sales/list/)：$0.035/次 · 每页约 16 个商品
