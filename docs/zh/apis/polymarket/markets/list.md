# Polymarket 市场 API

> Polymarket 上的市场（单个问题），按所选排序（默认按累计成交额）：每个问题的结果和价格、结束后的结算结果、累计和最近 24 小时成交额（7 天的在 ext.volume_7d）、流动性、标签、所属事件和时间。翻页最多 300 个市场。

网页版：https://okdata.online/zh/apis/polymarket/markets/list/

- **接口**：`GET /v1/polymarket/list/markets`
- **ID**：`polymarket.list.markets`
- **价格**：$0.016/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，PredictionMarket 对象）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.016，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 否 |  | 在标题里查找的词，至少 3 个字符；不填则按所选排序列出全部。（例：`nba`） |
| `sort` | string: volume / volume_1d / volume_7d / open_interest / trades_1d / created / expiration / price_desc / price_asc | 否 | `volume` | 按累计成交额（默认）、最近 24 小时或 7 天成交额、未平仓额、最近 24 小时成交笔数、最新创建、最快结束，或价格从高到低、从低到高排序。 |
| `status` | string: open / closed / all | 否 | `open` | 交易中（open，默认）、已结束（closed）或全部（all）。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [PredictionMarket](https://okdata.online/zh/docs/objects/prediction_market/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | slug；市场的 slug 可传给 polymarket.list.trades。 |
| `url` | string \| null | 页面地址。 |
| `title` | string | 问题，或事件的名称。 |
| `description` | string \| null | 平台给出的结算规则说明。 |
| `status` | string \| null | open（交易中）或 closed（已结束）。 |
| `outcomes` | Outcome[] | 各结果及其价格；事件列出其下市场的结果，最多 10 个市场。 |
| `winning_outcome` | string \| null | 结束后结算的结果。 |
| `market_count` | integer \| null | 事件下的市场数；市场本身为 null。 |
| `volume` | number \| null | 累计成交额，美元。 |
| `volume_24h` | number \| null | 最近 24 小时成交额，美元。 |
| `liquidity` | number \| null | 订单簿上的流动性，美元。 |
| `open_interest` | number \| null | 未平仓份额的价值，美元（有的话）。 |
| `tags` | string[] | 平台的标签。 |
| `event_id` | string \| null | 市场所属的事件（slug）。 |
| `image_url` | string \| null | 配图。 |
| `start_at` | string \| null | 开始交易时间，ISO 8601，UTC。 |
| `end_at` | string \| null | 预定结束时间，ISO 8601，UTC。 |
| `closed_at` | string \| null | 实际结束时间，ISO 8601，UTC。 |
| `created_at` | string \| null | 创建时间，ISO 8601，UTC。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl "https://api.okdata.online/v1/polymarket/list/markets" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/polymarket/list/markets",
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
const url = new URL('https://api.okdata.online/v1/polymarket/list/markets');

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
    "capability": "polymarket.list.markets"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Polymarket 市场」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "will-it-snow-in-denver-on-christmas-day",
        "url": "https://polymarket.com/event/will-it-snow-in-denver-on-christmas-day",
        "title": "Will it snow in Denver on Christmas Day?",
        "description": "This market will resolve to \"Yes\" if measurable snow falls at Denver International Airport on December 25.",
        "status": "open",
        "outcomes": [
          {
            "label": "Yes",
            "price": 0.41,
            "market_id": null,
            "market_title": null
          }
        ],
        "winning_outcome": null,
        "market_count": null,
        "volume": 1284530.5,
        "volume_24h": 40210.75,
        "liquidity": 52300.2,
        "open_interest": null,
        "tags": [
          "Weather"
        ],
        "event_id": "will-it-snow-in-denver-on-christmas-day",
        "image_url": null,
        "start_at": "2026-12-01T17:00:00Z",
        "end_at": "2026-12-26T05:00:00Z",
        "closed_at": null,
        "created_at": "2026-11-30T21:14:09Z"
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
    "capability": "polymarket.list.markets",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### Polymarket 市场接口多少钱？

每次调用 $0.016，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.016 的调用。

### 需要Polymarket账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Polymarket上的公开数据，不会用到你自己的Polymarket账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Polymarket不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Polymarket的其他接口

- [Polymarket 事件](https://okdata.online/zh/apis/polymarket/events/list/)：$0.016/次 · 每页约 20 条结果
- [Polymarket 市场成交](https://okdata.online/zh/apis/polymarket/markets/trades/list/)：$0.016/次 · 每页约 50 条结果
- [Polymarket 单个市场](https://okdata.online/zh/apis/polymarket/markets/get/)：$0.0025/次
- [Polymarket 买卖盘](https://okdata.online/zh/apis/polymarket/markets/order_book/get/)：$0.005/次
- [Polymarket 单个事件](https://okdata.online/zh/apis/polymarket/events/get/)：$0.0025/次
- [Polymarket 标签](https://okdata.online/zh/apis/polymarket/tags/list/)：$0.007/次 · 每页约 50 条结果
- [Polymarket 体育项目和联赛](https://okdata.online/zh/apis/polymarket/sports/list/)：$0.007/次 · 每页约 500 条结果
- [Polymarket 系列](https://okdata.online/zh/apis/polymarket/series/list/)：$0.016/次 · 每页约 20 条结果
