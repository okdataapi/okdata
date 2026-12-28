# 1688 运费 API

> 按供应商的运费模板，算 1688 商品寄到某个省的运费：首重（首件）费用、续重（续件）每档费用，以及 1688 算出的总运费（有的话）。

网页版：https://okdata.online/zh/apis/alibaba_1688/products/shipping/get/

- **接口**：`GET /v1/alibaba_1688/products/shipping/get`
- **ID**：`alibaba_1688.products.shipping.get`
- **价格**：$0.035/次
- **返回**：一个 ShippingQuote 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价

## 价格

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 1688 商品 ID：detail.1688.com/offer/<id>.html 里的数字。（例：`1083411694147`） |
| `province` | string | 是 |  | 收货省份，中文或拼音：广东、Guangdong、gd。（例：`广东`） |
| `quantity` | integer | 否 | `1` | 件数。（例：`10`） |
| `weight_kg` | string | 否 |  | 总重量（kg），按重量计费的模板用。（例：`2.5`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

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
curl -G "https://api.okdata.online/v1/alibaba_1688/products/shipping/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1083411694147' \
  --data-urlencode 'province=广东'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/products/shipping/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1083411694147", "province": "广东"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/products/shipping/get');
url.searchParams.set('id', "1083411694147");
url.searchParams.set('province', "广东");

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
    "capability": "alibaba_1688.products.shipping.get",
    "id": "1083411694147",
    "province": "广东"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「1688 运费」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "product_id": "1083411694147",
      "destination": "广东",
      "unit": "kg",
      "first_units": 1,
      "first_fee": 6,
      "next_units": 1,
      "next_fee": 2,
      "quantity": 1,
      "weight_kg": null,
      "total_fee": null,
      "currency": "CNY"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.shipping.get",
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

### 1688 运费接口多少钱？

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要1688账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是1688上的公开数据，不会用到你自己的1688账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 1688不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 1688的其他接口

- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/)：$0.035/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/)：$0.035/次
- [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/)：$0.035/次 · 每页约 20 个商品
- [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/)：$0.035/次 · 每页约 20 个商品
- [1688 跨境商品搜索](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search/)：$0.035/次 · 每页约 20 个商品
- [1688 跨境以图搜货](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search_by_image/)：$0.035/次 · 每页约 20 个商品
- [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/)：$0.035/次 · 每页约 20 条结果
- [1688 类目](https://okdata.online/zh/apis/alibaba_1688/categories/list/)：$0.035/次 · 每页约 52 条结果
- [1688 类目商品](https://okdata.online/zh/apis/alibaba_1688/categories/products/list/)：$0.035/次 · 每页约 20 个商品
- [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/)：$0.035/次
- [1688 店铺分类](https://okdata.online/zh/apis/alibaba_1688/shops/categories/list/)：$0.035/次 · 每页约 10 条结果
- [1688 图片上传（以图搜货用）](https://okdata.online/zh/apis/alibaba_1688/images/upload/)：$0.035/次
- [1688 商品详情图](https://okdata.online/zh/apis/alibaba_1688/products/detail_images/get/)：$0.035/次
- [1688 珠峰榜商家排行](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/list/)：$0.06/次 · 每页约 50 条结果
- [1688 珠峰榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/categories/list/)：$0.007/次 · 每页约 340 条结果
- [1688 一件代发选品](https://okdata.online/zh/apis/alibaba_1688/dropship/products/search/)：$0.06/次 · 每页约 50 个商品
- [1688 跨境选品](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/list/)：$0.028/次 · 每页约 30 个商品
- [1688 跨境推荐](https://okdata.online/zh/apis/alibaba_1688/cross_border/recommendations/list/)：$0.06/次 · 每页约 30 个商品
- [1688 一件代发筛选项](https://okdata.online/zh/apis/alibaba_1688/dropship/filters/list/)：$0.007/次 · 每页约 34 条结果
- [1688 一件代发类目](https://okdata.online/zh/apis/alibaba_1688/dropship/categories/list/)：$0.007/次 · 每页约 30 条结果
- [1688 批发选品](https://okdata.online/zh/apis/alibaba_1688/wholesale/products/search/)：$0.012/次 · 每页约 50 个商品
- [1688 企业采购商城类目](https://okdata.online/zh/apis/alibaba_1688/mall/categories/list/)：$0.007/次 · 每页约 173 条结果
- [1688 企业采购商城商品](https://okdata.online/zh/apis/alibaba_1688/mall/products/list/)：$0.06/次 · 每页约 20 个商品
- [1688 行家精选类目](https://okdata.online/zh/apis/alibaba_1688/expert/categories/list/)：$0.007/次 · 每页约 1288 条结果
- [1688 行家精选](https://okdata.online/zh/apis/alibaba_1688/expert/products/list/)：$0.06/次 · 每页约 10 个商品
- [1688 严选类目](https://okdata.online/zh/apis/alibaba_1688/strict/categories/list/)：$0.007/次 · 每页约 24 条结果
- [1688 严选](https://okdata.online/zh/apis/alibaba_1688/strict/products/list/)：$0.06/次 · 每页约 50 个商品
- [1688 限时拿样](https://okdata.online/zh/apis/alibaba_1688/samples/products/list/)：$0.06/次 · 每页约 10 个商品
- [1688 工厂档案](https://okdata.online/zh/apis/alibaba_1688/factories/get/)：$0.0035/次
- [1688 工厂评价](https://okdata.online/zh/apis/alibaba_1688/factories/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [1688 金牌制造工厂](https://okdata.online/zh/apis/alibaba_1688/factories/gold/list/)：$0.06/次 · 每页约 20 条结果
- [1688 金牌制造类目](https://okdata.online/zh/apis/alibaba_1688/factories/gold/categories/list/)：$0.007/次 · 每页约 40 条结果
- [1688 工厂排行榜](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/list/)：$0.06/次 · 每页约 20 条结果
- [1688 工厂榜单目录](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/categories/list/)：$0.007/次 · 每页约 28 条结果
- [1688 找工厂推荐](https://okdata.online/zh/apis/alibaba_1688/factories/recommended/list/)：$0.06/次 · 每页约 20 条结果
- [1688 找工厂筛选项](https://okdata.online/zh/apis/alibaba_1688/factories/filters/list/)：$0.007/次 · 每页约 450 条结果
- [1688 相似工厂](https://okdata.online/zh/apis/alibaba_1688/factories/similar/list/)：$0.06/次 · 每页约 15 条结果
- [1688 必采好店榜](https://okdata.online/zh/apis/alibaba_1688/shops/picks/list/)：$0.06/次 · 每页约 12 条结果
- [1688 必采好店榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/picks/categories/list/)：$0.007/次 · 每页约 2322 条结果
- [1688 商品评价概览](https://okdata.online/zh/apis/alibaba_1688/products/review_summary/get/)：$0.0035/次
- [1688 定制货盘类目](https://okdata.online/zh/apis/alibaba_1688/custom/categories/list/)：$0.007/次 · 每页约 48 条结果
- [1688 定制货盘](https://okdata.online/zh/apis/alibaba_1688/custom/products/list/)：$0.009/次 · 每页约 20 个商品
- [1688 热搜词](https://okdata.online/zh/apis/alibaba_1688/trends/list/)：$0.007/次 · 每页约 10 条榜单
- [1688 搜索联想词](https://okdata.online/zh/apis/alibaba_1688/suggestions/list/)：$0.012/次 · 每页约 14 条榜单
