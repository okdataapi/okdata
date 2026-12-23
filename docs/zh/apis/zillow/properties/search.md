# Zillow 房源搜索 API

> 按美国城市、县、街区或邮编搜 Zillow 上的房子，每页 20 套：房子的 Zillow 页面、街道地址、卧室和卫生间数、室内面积。不含挂牌价；单套房子的 Zestimate 估价、税务评估和上次成交用 zillow.get.property 取。

网页版：https://okdata.online/zh/apis/zillow/properties/search/

- **接口**：`GET /v1/zillow/search/properties`
- **ID**：`zillow.search.properties`
- **价格**：$0.0035/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，Property 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 美国城市加州、县、街区或邮编。（例：`Austin, TX`） |
| `sort` | string: relevance / newest / recently_changed / price_asc / price_desc / bedrooms / bathrooms / sqft / lot_size / year_built | 否 | `relevance` | 排序：最相关（默认）、最新挂牌、最近变动、价格从低到高或从高到低、卧室数、卫生间数、室内面积、土地面积或建成年份。 |
| `price_min` | string | 否 |  | 最低价（美元）。（例：`300000`） |
| `price_max` | string | 否 |  | 最高价（美元）。（例：`900000`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Property](https://okdata.online/zh/docs/objects/property/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 房子在该网站上的 ID：Realtor.com 的 property id，Zillow 的 zpid。 |
| `url` | string \| null | 房子在该网站上的页面。 |
| `address` | string \| null | 街道地址，有单元号的带上单元号。 |
| `city` | string \| null | 城市。 |
| `state` | string \| null | 美国州的两位代码。 |
| `postal_code` | string \| null | 邮编。 |
| `status` | string \| null | 状态：for_sale（在售）、sold（已售）、for_rent（出租）等，用网站的说法，小写。 |
| `price` | number \| null | 网站显示的价格：挂牌价，已售的为成交价。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码。 |
| `type` | string \| null | 房屋类型：single_family（独栋）、condos（公寓）、townhomes（联排）等，用网站的说法，小写。 |
| `beds` | number \| null | 卧室数。 |
| `baths` | number \| null | 卫生间数。 |
| `area_sqft` | number \| null | 室内面积，平方英尺。 |
| `lot_sqft` | number \| null | 土地面积，平方英尺。 |
| `year_built` | integer \| null | 建成年份。 |
| `listed_at` | string \| null | 挂牌时间，ISO 8601，UTC（有的话）。 |
| `sold_at` | string \| null | 上次成交时间，ISO 8601，UTC（有的话）。 |
| `sold_price` | number \| null | 上次成交价（有的话）。 |
| `estimate` | number \| null | 网站对房子价值的估价（Zillow 的 Zestimate，有的话）。 |
| `rent_estimate` | number \| null | 网站估算的月租金（有的话）。 |
| `tax_assessed_value` | number \| null | 房产税的评估价值（有的话）。 |
| `days_on_market` | integer \| null | 在该网站上挂了多少天，按网站的算法。 |
| `broker` | string \| null | 挂牌的经纪公司（有的话）；不含经纪人个人。 |
| `image_url` | string \| null | 房子的一张照片（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/zillow/search/properties" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Austin, TX'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zillow/search/properties",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Austin, TX"},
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
const url = new URL('https://api.okdata.online/v1/zillow/search/properties');
url.searchParams.set('query', "Austin, TX");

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
    "capability": "zillow.search.properties",
    "query": "Austin, TX"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Zillow 房源搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "11026045",
        "url": "https://www.zillow.com/homedetails/18-Zelma-Dr-Greenville-SC-29617/11026045_zpid/",
        "address": null,
        "city": null,
        "state": "SC",
        "postal_code": "29617",
        "status": null,
        "price": null,
        "currency": "USD",
        "type": "single_family",
        "beds": 3,
        "baths": 3,
        "area_sqft": 2200,
        "lot_sqft": 16117,
        "year_built": 1966,
        "listed_at": null,
        "sold_at": "2015-09-24T00:00:00Z",
        "sold_price": 203500,
        "estimate": 406200,
        "rent_estimate": 2164,
        "tax_assessed_value": null,
        "days_on_market": 4107,
        "broker": null,
        "image_url": null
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
    "capability": "zillow.search.properties",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### Zillow 房源搜索接口多少钱？

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Zillow账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Zillow上的公开数据，不会用到你自己的Zillow账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Zillow不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Zillow的其他接口

- [Zillow 房源详情](https://okdata.online/zh/apis/zillow/properties/get/)：$0.0035/次
