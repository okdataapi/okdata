# Coupang 酷澎台湾畅销榜 API

> Coupang 酷澎台湾站某个类目的畅销榜，一次约 30 个，按商店的顺序：商品 ID、标题、链接、图片和价格（新台币）；ext 里有排名、类目、规格 ID 和卖家上架 ID、有立减时的立减后价格，以及是否火箭配送、是否海外直送、是否售罄、是否为推广位。

网页版：https://okdata.online/zh/apis/coupang/bestsellers/list/

- **接口**：`GET /v1/coupang/list/bestsellers`
- **ID**：`coupang.list.bestsellers`
- **价格**：$0.06/次 · 每页约 30 个商品
- **返回**：一页约 30 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.06，返回一页，约 30 个商品。抓 1,000 个商品大约要 34 次调用，合计 $2.04。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `category` | string: mobile / computer / electronics / food / beauty / health / pets / baby / kitchen / furniture / personal_care / living / hobby / sports / office / men_clothing / women_clothing / baby_fashion | 否 | `mobile` | 哪个类目：mobile 手机（默认）、computer 电脑、electronics 家电、food 食品、beauty 美妆、health 保健、pets 宠物、baby 母婴、kitchen 厨房、furniture 家具、personal_care 个护、living 生活、hobby 兴趣、sports 运动、office 办公、men_clothing 男装、women_clothing 女装、baby_fashion 童装。 |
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
curl "https://api.okdata.online/v1/coupang/list/bestsellers" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/coupang/list/bestsellers",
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
const url = new URL('https://api.okdata.online/v1/coupang/list/bestsellers');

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
    "capability": "coupang.list.bestsellers"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Coupang 酷澎台湾畅销榜」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "687884264652839",
        "url": "https://www.tw.coupang.com/products/687884264652839?itemId=491825643028488&vendorItemId=491825643044870",
        "title": "Type-C 60W PD 編織快充線 2m 灰白色",
        "price": 110,
        "original_price": null,
        "currency": "TWD",
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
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
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "coupang.list.bestsellers",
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

### Coupang 酷澎台湾畅销榜接口多少钱？

每次调用 $0.06，返回一页，约 30 个商品。抓 1,000 个商品大约要 34 次调用，合计 $2.04。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要Coupang 酷澎账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Coupang 酷澎上的公开数据，不会用到你自己的Coupang 酷澎账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Coupang 酷澎不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Coupang 酷澎的其他接口

- [Coupang 酷澎韩国类目商品](https://okdata.online/zh/apis/coupang/categories/products/list/)：$0.06/次 · 每页约 32 个商品
- [Coupang 酷澎韩国热销和降价商品](https://okdata.online/zh/apis/coupang/products/popular/list/)：$0.06/次 · 每页约 32 个商品
- [Coupang 酷澎韩国商品和价格走势](https://okdata.online/zh/apis/coupang/products/get/)：$0.005/次
- [Coupang 酷澎台湾商品搜索](https://okdata.online/zh/apis/coupang/products/search/)：$0.06/次 · 每页约 25 个商品
- [Coupang 酷澎韩国商品搜索](https://okdata.online/zh/apis/coupang/products/search_korea/)：$0.0035/次 · 每页约 60 个商品
