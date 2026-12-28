# 商品条码查询 API

> 查商品条码在中国条码登记里对应的商品：名称、品牌、规格（比如 250毫升）、分类、注册条码的企业及其地址和注册状态，以及登记了的尺寸和重量。没有登记的条码返回 not_found。

网页版：https://okdata.online/zh/apis/all/barcodes/get/

- **接口**：`GET /v1/all/get/barcode_product`
- **ID**：`all.get.barcode_product`
- **价格**：$0.007/次
- **返回**：一个 BarcodeProduct 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价

## 价格

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 条码：8 到 14 位数字（EAN-13、EAN-8、GTIN-14）。（例：`6920202888883`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [BarcodeProduct](https://okdata.online/zh/docs/objects/barcode_product/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `barcode` | string | 查询的条码（EAN-13 等）。 |
| `name` | string \| null | 登记的商品名称。 |
| `brand` | string \| null | 品牌。 |
| `spec` | string \| null | 规格，比如净含量（250毫升）。 |
| `category` | string \| null | 商品分类（有登记的话）。 |
| `manufacturer` | string \| null | 注册这个条码的企业。 |
| `manufacturer_address` | string \| null | 该企业的登记地址（有的话）。 |
| `registration_status` | string \| null | 条码注册状态（有效等）。 |
| `gross_weight` | string \| null | 登记的毛重，带单位。 |
| `width` | string \| null | 登记的宽度，带单位。 |
| `height` | string \| null | 登记的高度，带单位。 |
| `depth` | string \| null | 登记的深度，带单位。 |
| `image_url` | string \| null | 商品图片（能提供的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/get/barcode_product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6920202888883'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/get/barcode_product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6920202888883"},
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
const url = new URL('https://api.okdata.online/v1/all/get/barcode_product');
url.searchParams.set('id', "6920202888883");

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
    "capability": "all.get.barcode_product",
    "id": "6920202888883"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「商品条码查询」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "barcode": "6920202888883",
      "name": "红牛维生素功能饮料",
      "brand": "红牛",
      "spec": "250毫升",
      "category": null,
      "manufacturer": "红牛维他命饮料有限公司",
      "manufacturer_address": "北京市怀柔区雁栖工业开发区88号",
      "registration_status": "有效",
      "gross_weight": null,
      "width": null,
      "height": null,
      "depth": null,
      "image_url": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "all.get.barcode_product",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### 商品条码查询接口多少钱？

每次调用 $0.007，返回一个结果。查 1,000 次共 $7.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要全网账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是全网上的公开数据，不会用到你自己的全网账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 全网不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 全网的其他接口

- [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/)：$0.028/次
- [全网热榜](https://okdata.online/zh/apis/all/trends/list/)：$0.035/次 · 每页约 400 条榜单
- [城市实时天气](https://okdata.online/zh/apis/all/weather/get/)：$0.0025/次
- [城市 7 天天气预报](https://okdata.online/zh/apis/all/weather/forecast/)：$0.0025/次 · 每页约 7 条结果
- [城市逐小时天气](https://okdata.online/zh/apis/all/weather/hourly/)：$0.0025/次 · 每页约 25 条结果
- [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/)：$0.0025/次 · 每页约 11 条结果
- [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/)：$0.0025/次
- [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/)：$0.0025/次 · 每页约 50 条结果
- [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/)：$0.007/次 · 每页约 10 条结果
- [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/)：$0.06/次 · 每页约 10 条帖子
