# 银行外汇牌价 API

> 中国一家银行的外汇牌价：每种外币的现汇买入价（bid）、现汇卖出价（ask）、银行公布的中间价（有的话）和更新时间，单位是每 100 外币合多少人民币。现钞买入价、现钞卖出价和银行折算价在 ext。

网页版：https://okdata.online/zh/apis/all/exchange_rates/list/

- **接口**：`GET /v1/all/list/bank_exchange_rates`
- **ID**：`all.list.bank_exchange_rates`
- **价格**：$0.0025/次 · 每页约 50 条结果
- **返回**：一页约 50 条结果（`data.items`，Quote 对象）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.0025，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.05。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string: boc / icbc / abchina / ccb / bankcomm / cmbchina / cebbank / spdb / cib / ecitic | 否 | `boc` | 银行：中国银行（boc）、中国工商银行（icbc）、中国农业银行（abchina）、中国建设银行（ccb）、交通银行（bankcomm）、招商银行（cmbchina）、中国光大银行（cebbank）、浦发银行（spdb）、兴业银行（cib）、中信银行（ecitic）；默认中国银行。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Quote](https://okdata.online/zh/docs/objects/quote/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string \| null | 传给该平台其他接口的值：Yahoo Finance 上是股票代码；代币是它的 id（bitcoin、usd-coin，有的话）。 |
| `rank` | integer \| null | 在榜单或列表里的位置，从 1 开始；按代码查询时为 null。 |
| `symbol` | string | 股票代码、合约代码或代币符号。 |
| `name` | string \| null | 名称：公司、基金或代币；期权合约是标的、到期日、行权价和看涨或看跌。 |
| `type` | string \| null | 类型：equity（股票）、etf、mutualfund（共同基金）、index（指数）、cryptocurrency（加密货币）等；期权合约为 call 或 put。 |
| `exchange` | string \| null | 交易所，用平台的叫法。 |
| `currency` | string \| null | 价格的货币，ISO 4217 代码。 |
| `price` | number \| null | 最新价，单位见 currency。 |
| `change` | number \| null | 较前一收盘价的涨跌额，单位见 currency。 |
| `change_pct` | number \| null | 同一涨跌的百分比（1.5 即 1.5%）。 |
| `bid` | number \| null | 买一价（有的话）。 |
| `ask` | number \| null | 卖一价（有的话）。 |
| `volume` | number \| null | 当日成交量：股数或合约数；代币为最近 24 小时成交额，单位见 currency。 |
| `market_cap` | number \| null | 市值，单位见 currency。 |
| `at` | string \| null | 价格的时间，ISO 8601，UTC（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/list/bank_exchange_rates" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=boc'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/bank_exchange_rates",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "boc"},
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
const url = new URL('https://api.okdata.online/v1/all/list/bank_exchange_rates');
url.searchParams.set('id', "boc");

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
    "capability": "all.list.bank_exchange_rates",
    "id": "boc"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「银行外汇牌价」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "AAPL",
        "rank": null,
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "type": "equity",
        "exchange": "NasdaqGS",
        "currency": "USD",
        "price": 272.41,
        "change": 3.12,
        "change_pct": 1.16,
        "bid": null,
        "ask": null,
        "volume": 48210400,
        "market_cap": 4048000000000,
        "at": null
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
    "capability": "all.list.bank_exchange_rates",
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

### 银行外汇牌价接口多少钱？

每次调用 $0.0025，返回一页，约 50 条结果。抓 1,000 条结果大约要 20 次调用，合计 $0.05。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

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
- [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/)：$0.007/次
- [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/)：$0.007/次 · 每页约 10 条结果
- [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/)：$0.06/次 · 每页约 10 条帖子
