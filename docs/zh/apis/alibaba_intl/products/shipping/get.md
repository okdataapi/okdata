# 阿里巴巴国际站运费估算 API

> 把阿里巴巴国际站的一个商品寄到某个国家要多少运费：按指定数量（不填按起订量）算的运费、每种运输方式的运费和运输天数、发货地、备货天数，以及是否含进口税费。

网页版：https://okdata.online/zh/apis/alibaba_intl/products/shipping/get/

- **接口**：`GET /v1/alibaba_intl/get/product_shipping`
- **ID**：`alibaba_intl.get.product_shipping`
- **价格**：$0.035/次
- **返回**：一个 ShippingQuote 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价

## 价格

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 商品 ID（一串数字）：alibaba.com/product-detail/ 链接末尾的数字。id 和 url 二选一。（例：`1601725735477`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.alibaba.com/product-detail/Phone-Case_1601725735477.html`） |
| `country` | string | 是 |  | 寄到哪里：两位国家代码，如 US、DE、GB。（例：`DE`） |
| `quantity` | integer | 否 |  | 件数，按商品的计量单位；不填按起订量。（例：`100`） |
| `ship_from` | string | 否 |  | 发货仓所在国，商品在多国有库存时用；默认 CN。两位国家代码，如 US、DE、IN。（例：`CN`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [ShippingQuote](https://okdata.online/zh/docs/objects/shipping_quote/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `product_id` | string | 商品 ID。 |
| `destination` | string | 寄往的地区，以显示为准。 |
| `unit` | string \| null | 运费按什么计：kg 或件。 |
| `first_units` | number \| null | 首重（首件）有多少，单位见 unit。 |
| `first_fee` | number \| null | 首重（首件）运费，单位见 currency。 |
| `next_units` | number \| null | 续重（续件）每档多少，单位见 unit。 |
| `next_fee` | number \| null | 每档续重（续件）的运费。 |
| `quantity` | integer \| null | 按多少件算的。 |
| `weight_kg` | number \| null | 按多重算的（kg），给了的话。 |
| `total_fee` | number \| null | 这个件数或重量的总运费；商城不算时为 null（按上面的首续重自己算）。 |
| `currency` | string | ISO 4217 货币代码。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/alibaba_intl/get/product_shipping" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1601725735477' \
  --data-urlencode 'country=DE'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/get/product_shipping",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1601725735477", "country": "DE"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/alibaba_intl/get/product_shipping');
url.searchParams.set('id', "1601725735477");
url.searchParams.set('country', "DE");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "alibaba_intl.get.product_shipping",
    "id": "1601725735477",
    "country": "DE"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「阿里巴巴国际站运费估算」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "1601725735477",
      "destination": "DE",
      "unit": "pieces",
      "first_units": 1,
      "first_fee": 6,
      "next_units": 1,
      "next_fee": 2,
      "quantity": 10,
      "weight_kg": null,
      "total_fee": 0.52,
      "currency": "USD"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_intl.get.product_shipping",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### 阿里巴巴国际站运费估算接口多少钱？

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要阿里巴巴国际站账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是阿里巴巴国际站上的公开数据，不会用到你自己的阿里巴巴国际站账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 阿里巴巴国际站不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 阿里巴巴国际站的其他接口

- [阿里巴巴国际站采购需求（RFQ）](https://okdata.online/zh/apis/alibaba_intl/buying_requests/list/)：$0.06/次 · 每页约 20 条帖子
- [阿里巴巴国际站采购需求详情](https://okdata.online/zh/apis/alibaba_intl/buying_requests/get/)：$0.0025/次
- [阿里巴巴国际站相关商品](https://okdata.online/zh/apis/alibaba_intl/products/related/)：$0.06/次 · 每页约 100 个商品
- [阿里巴巴国际站可定制商品](https://okdata.online/zh/apis/alibaba_intl/products/customizable/list/)：$0.06/次 · 每页约 120 个商品
- [阿里巴巴国际站以图搜货](https://okdata.online/zh/apis/alibaba_intl/products/search_by_image/)：$0.007/次 · 每页约 20 个商品
- [阿里巴巴国际站供应商搜索](https://okdata.online/zh/apis/alibaba_intl/suppliers/search/)：$0.035/次 · 每页约 20 条结果
- [阿里巴巴国际站类目供应商排行](https://okdata.online/zh/apis/alibaba_intl/suppliers/top/list/)：$0.06/次 · 每页约 20 条结果
- [阿里巴巴国际站供应商评价](https://okdata.online/zh/apis/alibaba_intl/suppliers/reviews/list/)：$0.045/次 · 每页约 20 条评价
- [阿里巴巴国际站供应商详情](https://okdata.online/zh/apis/alibaba_intl/suppliers/get/)：$0.0025/次
- [阿里巴巴国际站供应商商品](https://okdata.online/zh/apis/alibaba_intl/suppliers/products/list/)：$0.028/次 · 每页约 16 个商品
- [阿里巴巴国际站商品搜索](https://okdata.online/zh/apis/alibaba_intl/products/search/)：$0.005/次 · 每页约 48 个商品
- [阿里巴巴国际站商品详情](https://okdata.online/zh/apis/alibaba_intl/products/get/)：$0.0025/次
- [阿里巴巴国际站商品评价](https://okdata.online/zh/apis/alibaba_intl/products/reviews/list/)：$0.016/次 · 每页约 20 条评价
- [阿里巴巴国际站类目](https://okdata.online/zh/apis/alibaba_intl/categories/list/)：$0.007/次 · 每页约 50 条结果
- [阿里巴巴国际站类目商品](https://okdata.online/zh/apis/alibaba_intl/categories/products/list/)：$0.06/次 · 每页约 48 个商品
- [阿里巴巴国际站搜索联想词](https://okdata.online/zh/apis/alibaba_intl/keywords/related/)：$0.007/次 · 每页约 10 条结果
- [阿里巴巴国际站热门搜索](https://okdata.online/zh/apis/alibaba_intl/trends/list/)：$0.007/次 · 每页约 18 条榜单
