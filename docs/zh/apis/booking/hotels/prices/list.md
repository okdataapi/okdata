# Booking.com 每晚房价 API

> Booking.com 酒店从 start_date（默认今天）到 end_date（不填为往后 7 晚，最多 30 晚）之间，每个入住日住一晚的房价：每晚每个在售房型的每种报价一行（同一房型可能有含不含早餐、可否退款等几种报价），价格为 2 位成人 1 间房的美元价，有折扣时带折前价，还有剩余房间数；床型、面积、可住人数、餐食和能否免费取消在 ext 里。place_id 是 booking.hotels.get 返回的酒店 ID。

网页版：https://okdata.online/zh/apis/booking/hotels/prices/list/

- **接口**：`GET /v1/booking/list/room_prices`
- **ID**：`booking.list.room_prices`
- **价格**：$0.0035/次 · 每页约 1200 条结果
- **返回**：一页约 1200 条结果（`data.items`，StayAvailability 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.0035，返回一页，约 1200 条结果。抓 1,000 条结果大约要 1 次调用，合计 $0.0035。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | Booking.com 酒店链接，https://www.booking.com/hotel/<国家>/<名称>.html。（例：`https://www.booking.com/hotel/jp/park-hyatt-tokyo.html`） |
| `start_date` | string | 否 |  | 第一个入住日期，YYYY-MM-DD；不填为今天。（例：`2027-01-10`） |
| `end_date` | string | 否 |  | 最后一个入住日期，YYYY-MM-DD，最多在 start_date 29 天后；不填为往后 7 晚。（例：`2027-01-16`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [StayAvailability](https://okdata.online/zh/docs/objects/stay_availability/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `place_id` | string | 房源或酒店：Airbnb 是房源 ID，Booking.com 是酒店 ID，与 airbnb.listings.get、booking.hotels.get 给出的一致。 |
| `date` | string | 这一晚的日期，YYYY-MM-DD，当地时间；房价列表里是住一晚的入住日。 |
| `room` | string \| null | 这一行报价的房型，用平台的叫法；整套预订的房源（Airbnb）为 null。 |
| `available` | boolean \| null | 这一晚能否预订。 |
| `price` | number \| null | 这一晚的价格，单位见 currency；未显示时为 null。 |
| `original_price` | number \| null | 有折扣时的折前价。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `rooms_left` | integer \| null | 这个价格下该房型的剩余房间数（有显示时）。 |
| `min_nights` | integer \| null | 从这一晚起最少要住几晚。 |
| `max_nights` | integer \| null | 从这一晚起最多可住几晚。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/booking/list/room_prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.booking.com/hotel/jp/park-hyatt-tokyo.html'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/booking/list/room_prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"},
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
const url = new URL('https://api.okdata.online/v1/booking/list/room_prices');
url.searchParams.set('url', "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html");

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
    "capability": "booking.list.room_prices",
    "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Booking.com 每晚房价」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "place_id": "179810",
        "date": "2027-01-10",
        "room": "Deluxe Room with Two Double Beds",
        "available": true,
        "price": 1317.09,
        "original_price": null,
        "currency": "USD",
        "rooms_left": 9,
        "min_nights": null,
        "max_nights": null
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
    "capability": "booking.list.room_prices",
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

### Booking.com 每晚房价接口多少钱？

每次调用 $0.0035，返回一页，约 1200 条结果。抓 1,000 条结果大约要 1 次调用，合计 $0.0035。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Booking.com 缤客账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Booking.com 缤客上的公开数据，不会用到你自己的Booking.com 缤客账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Booking.com 缤客不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Booking.com 缤客的其他接口

- [Booking.com 酒店搜索](https://okdata.online/zh/apis/booking/hotels/search/)：$0.0035/次 · 每页约 10 条结果
- [Booking.com 酒店详情](https://okdata.online/zh/apis/booking/hotels/get/)：$0.0035/次
- [Booking.com 住客点评](https://okdata.online/zh/apis/booking/hotels/reviews/list/)：$0.0035/次 · 每页约 20 条评价
