# Agoda 酒店搜索 API

> 按城市和日期搜 Agoda 酒店，每页 20 家：酒店 ID（agoda.list.hotel_reviews 用的就是它）、名称、链接、图片、地图位置、住客评分（换算为 5 星制，10 分制原分在 ext.score）、评价数，ext 里有酒店星级、所在片区和城市、每间每晚的税前和含税价格（美元，ext.price_per_night、ext.price_per_night_with_tax）、入住和退房日期及晚数，以及符合条件的酒店总数（ext.total_hotels）。价格按 2 位成人 1 间房；不填 start_date 时按 14 天后住一晚查。这几天没有报价的酒店不带价格。

网页版：https://okdata.online/zh/apis/agoda/hotels/search/

- **接口**：`GET /v1/agoda/search/hotels`
- **ID**：`agoda.search.hotels`
- **价格**：$0.0025/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，Place 对象）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.0025，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `city` | string | 是 |  | 城市：名称（如 Osaka），或更稳妥的 Agoda 城市 ID（agoda.search.cities 结果里的 id，如 9590），同名城市不会弄混。（例：`9590`） |
| `start_date` | string | 否 |  | 入住日期，YYYY-MM-DD，今天或以后；不填为 14 天后。（例：`2027-01-08`） |
| `end_date` | string | 否 |  | 退房日期，YYYY-MM-DD，只能和 start_date 一起给，在其后 1 到 30 晚；不填为入住次日。（例：`2027-01-09`） |
| `price_min` | string | 否 |  | 每间每晚最低价（美元），取整数。（例：`50`） |
| `price_max` | string | 否 |  | 每间每晚最高价（美元），取整数，不低于 price_min。（例：`150`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Place](https://okdata.online/zh/docs/objects/place/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 地点在平台上的 ID（Google 地图上是 Google 的地点 ID）。 |
| `name` | string | 商户名称。 |
| `url` | string \| null | 平台上的地点页。 |
| `category` | string \| null | 主类别，平台原文。 |
| `categories` | string[] \| null | 所有类别。 |
| `address` | string \| null | 地址。 |
| `phone` | string \| null | 商户电话。 |
| `website` | string \| null | 商户官网。 |
| `rating` | number \| null | 平均星级，1 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `price_level` | string \| null | 价位（如「$$」），平台显示的话。 |
| `latitude` | number \| null | 纬度。 |
| `longitude` | number \| null | 经度。 |
| `hours` | object \| null | 按星期的营业时间，Google 原文。 |
| `open_state` | string \| null | 抓取时是否营业，Google 原文。 |
| `description` | string \| null | 平台对该地点的简介。 |
| `thumbnail_url` | string \| null | 照片。 |
| `rank` | integer \| null | 在结果里的位置，从 1 开始。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/agoda/search/hotels" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=9590'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/agoda/search/hotels",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city": "9590"},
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
const url = new URL('https://api.okdata.online/v1/agoda/search/hotels');
url.searchParams.set('city', "9590");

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
    "capability": "agoda.search.hotels",
    "city": "9590"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Agoda 酒店搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "48925496",
        "name": "CANDEO HOTELS Osaka The Tower",
        "url": "https://www.agoda.com/candeo-hotels-osaka-the-tower/hotel/osaka-jp.html",
        "category": null,
        "categories": null,
        "address": null,
        "phone": null,
        "website": null,
        "rating": 4.45,
        "reviews": 18894,
        "price_level": null,
        "latitude": 34.695701599121094,
        "longitude": 135.50048828125,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": null,
        "description": null,
        "thumbnail_url": "https://pix8.agoda.net/hotelImages/48925496/0/d0afaa217699282a7aebbf66fb85e192.jpeg?ce=2",
        "rank": 1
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
    "capability": "agoda.search.hotels",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### Agoda 酒店搜索接口多少钱？

每次调用 $0.0025，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要Agoda 安可达账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Agoda 安可达上的公开数据，不会用到你自己的Agoda 安可达账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Agoda 安可达不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Agoda 安可达的其他接口

- [Agoda 城市搜索](https://okdata.online/zh/apis/agoda/cities/search/)：$0.0025/次 · 每页约 20 条结果
- [Agoda 酒店评价](https://okdata.online/zh/apis/agoda/hotels/reviews/list/)：$0.0025/次 · 每页约 20 条评价
