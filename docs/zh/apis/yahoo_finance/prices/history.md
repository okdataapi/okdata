# Yahoo Finance 历史行情 API

> 按代码取 Yahoo Finance 历史行情，从早到晚：每根 K 线的开盘、最高、最低、收盘和成交量，分红（ext.dividends）和拆股（ext.stock_splits）记在发生的那天。1 分钟 K 线约可回溯 7 天，5 到 30 分钟约 60 天，1 小时约 2 年。

网页版：https://okdata.online/zh/apis/yahoo_finance/prices/history/

- **接口**：`GET /v1/yahoo_finance/history/prices`
- **ID**：`yahoo_finance.history.prices`
- **价格**：$0.0035/次 · 每页约 21 条结果
- **返回**：一页约 21 条结果（`data.items`，PricePoint 对象）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.0035，返回一页，约 21 条结果。抓 1,000 条结果大约要 48 次调用，合计 $0.168。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | Yahoo Finance 写法的代码：AAPL、BRK-B、0700.HK、^GSPC、BTC-USD、EURUSD=X。不支持按公司名查。（例：`AAPL`） |
| `period` | string: 1mo / 5d / 1d / 3mo / 6mo / 1y / 2y / 5y / 10y / ytd / max | 否 | `1mo` | 回溯多久：1 个月（默认）、1 或 5 天、3 或 6 个月、1、2、5 或 10 年、今年以来，或全部。 |
| `by` | string: 1d / 1wk / 1mo / 1h / 30m / 15m / 5m / 1m | 否 | `1d` | 每根 K 线的周期：1 天（默认）、1 周、1 个月、1 小时，或 30、15、5、1 分钟。 |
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
curl -G "https://api.okdata.online/v1/yahoo_finance/history/prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/history/prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "AAPL"},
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
const url = new URL('https://api.okdata.online/v1/yahoo_finance/history/prices');
url.searchParams.set('id', "AAPL");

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
    "capability": "yahoo_finance.history.prices",
    "id": "AAPL"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Yahoo Finance 历史行情」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "AAPL",
        "name": null,
        "at": "2026-12-21T14:30:00Z",
        "price": 272.41,
        "open": 269.85,
        "high": 273.02,
        "low": 268.9,
        "volume": 48210400,
        "side": null,
        "currency": null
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
    "capability": "yahoo_finance.history.prices",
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

### Yahoo Finance 历史行情接口多少钱？

每次调用 $0.0035，返回一页，约 21 条结果。抓 1,000 条结果大约要 48 次调用，合计 $0.168。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Yahoo Finance 雅虎财经账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Yahoo Finance 雅虎财经上的公开数据，不会用到你自己的Yahoo Finance 雅虎财经账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Yahoo Finance 雅虎财经不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Yahoo Finance 雅虎财经的其他接口

- [Yahoo Finance 行情](https://okdata.online/zh/apis/yahoo_finance/quotes/get/)：$0.0035/次
- [Yahoo Finance 个股新闻](https://okdata.online/zh/apis/yahoo_finance/news/list/)：$0.0035/次 · 每页约 10 条结果
- [Yahoo Finance 财务报表](https://okdata.online/zh/apis/yahoo_finance/financials/list/)：$0.0035/次 · 每页约 16 条结果
- [Yahoo Finance 分析师评级](https://okdata.online/zh/apis/yahoo_finance/analyst_ratings/list/)：$0.0035/次 · 每页约 100 条结果
- [Yahoo Finance 期权链](https://okdata.online/zh/apis/yahoo_finance/options/list/)：$0.0035/次 · 每页约 80 条结果
- [Yahoo Finance 榜单](https://okdata.online/zh/apis/yahoo_finance/tickers/trending/)：$0.0035/次 · 每页约 10 条结果
