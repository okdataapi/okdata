# Kalshi 市场价格走势 API

> Kalshi 某个市场的价格 K 线，从早到晚，一次返回：默认最近 7 天的 1 小时线，也可取 24 小时的 1 分钟线或 30 天的日线，或自己设往回看多少小时。每根 K 线的开盘、最高、最低和收盘价（美元；Yes 合约到期最多付 1 美元，0.32 可理解为 32% 的概率）、成交量（volume），ext 里还有上一根的收盘价、未平仓量，以及这根结束时 Yes 的买价和卖价。没有成交的时段没有开高低收，但仍有买卖价。不提供交易者信息。

网页版：https://okdata.online/zh/apis/kalshi/prices/history/

- **接口**：`GET /v1/kalshi/history/prices`
- **ID**：`kalshi.history.prices`
- **价格**：$0.016/次 · 每页约 168 条结果
- **返回**：一页约 168 条结果（`data.items`，PricePoint 对象）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.016，返回一页，约 168 条结果。抓 1,000 条结果大约要 6 次调用，合计 $0.096。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | Kalshi 的市场代码（ticker），如 KXSB-27-SF（旧金山赢得 2027 年职业橄榄球总冠军）。（例：`KXSB-27-SF`） |
| `by` | string: 1h / 1m / 1d | 否 | `1h` | 每根 K 线的周期：1 小时（默认）、1 分钟或 1 天。 |
| `hours` | integer | 否 |  | 往回看多少小时，最多 2160（90 天），1 分钟线最多 72。不填时：1 分钟线 24 小时，1 小时线 168（7 天），日线 720（30 天）。（例：`168`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [PricePoint](https://okdata.online/zh/docs/objects/price_point/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `symbol` | string | 标的：股票代码或代币符号，预测市场成交所在的市场（slug），或二手交易的机型（机型 ID；页面不给 ID 时为机型名称）。 |
| `name` | string \| null | 预测市场成交时为所买卖的结果；二手交易为这台的成色等级和配置。 |
| `at` | string | K 线的开始时间、价格对应的时刻，或成交时间，ISO 8601，UTC。 |
| `price` | number \| null | K 线的收盘价、该时刻的价格，或成交价。 |
| `open` | number \| null | K 线的开盘价。 |
| `high` | number \| null | K 线的最高价。 |
| `low` | number \| null | K 线的最低价。 |
| `volume` | number \| null | K 线内的成交量，或这笔成交的数量。 |
| `side` | string \| null | 成交方向：buy（买）或 sell（卖）。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码（已知时）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/kalshi/history/prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=KXSB-27-SF'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kalshi/history/prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "KXSB-27-SF"},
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
const url = new URL('https://api.okdata.online/v1/kalshi/history/prices');
url.searchParams.set('id', "KXSB-27-SF");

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
    "capability": "kalshi.history.prices",
    "id": "KXSB-27-SF"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Kalshi 市场价格走势」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "KXSB-27-SF",
        "name": null,
        "at": "2026-12-23T03:00:00Z",
        "price": 0.32,
        "open": 0.32,
        "high": 0.32,
        "low": 0.31,
        "volume": 11270.87,
        "side": null,
        "currency": "USD"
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
    "capability": "kalshi.history.prices",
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

### Kalshi 市场价格走势接口多少钱？

每次调用 $0.016，返回一页，约 168 条结果。抓 1,000 条结果大约要 6 次调用，合计 $0.096。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.016 的调用。

### 需要Kalshi账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Kalshi上的公开数据，不会用到你自己的Kalshi账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Kalshi不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。
