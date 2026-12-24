# 代币排行榜 API

> 按市值（默认）、最近 24 小时成交额，或 24 小时涨跌（在市值前 250 名里排）排前 20 的代币，可看全部或某个分类，如 AI、DeFi、Layer 1、Layer 2、Meme、稳定币。每个代币的符号、名称、价格、24 小时涨跌幅（change_pct）、市值和 24 小时成交额（volume），单位美元；有的话 ext 里还有 24 小时最高最低价、完全稀释估值、供应量和历史最高最低价。

网页版：https://okdata.online/zh/apis/crypto/tokens/trending/

- **接口**：`GET /v1/crypto/trending/tokens`
- **ID**：`crypto.trending.tokens`
- **价格**：$0.022/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，Quote 对象）
- **状态**：预览
- **适合**：热点研究

## 价格

每次调用 $0.022，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $1.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `sort` | string: market_cap / volume_24h / change_24h | 否 | `market_cap` | 按市值（默认）、最近 24 小时成交额，或 24 小时涨跌（在市值前 250 名里排）排序。 |
| `category` | string: ai / ai_agents / l1 / l2 / defi / meme / gaming / stablecoin / rwa / depin / lst / sol_eco / base_eco | 否 |  | 只看一个分类：ai、ai_agents（AI 智能体）、l1（公链）、l2（二层网络）、defi、meme、gaming（游戏）、stablecoin（稳定币）、rwa（现实世界资产）、depin、lst（流动性质押）、sol_eco（Solana 生态）或 base_eco（Base 生态）；不填则看全部代币。 |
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
curl "https://api.okdata.online/v1/crypto/trending/tokens" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/crypto/trending/tokens",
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
const url = new URL('https://api.okdata.online/v1/crypto/trending/tokens');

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
    "capability": "crypto.trending.tokens"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「代币排行榜」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": null,
        "rank": 1,
        "symbol": "BTC",
        "name": "Bitcoin",
        "type": "cryptocurrency",
        "exchange": null,
        "currency": "USD",
        "price": 44898.94,
        "change": null,
        "change_pct": -2.3,
        "bid": null,
        "ask": null,
        "volume": 15391171313,
        "market_cap": 903363392747,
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
    "capability": "crypto.trending.tokens",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### 代币排行榜接口多少钱？

每次调用 $0.022，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $1.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.022 的调用。

### 需要加密货币账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是加密货币上的公开数据，不会用到你自己的加密货币账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 加密货币不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 加密货币的其他接口

- [代币价格](https://okdata.online/zh/apis/crypto/quotes/get/)：$0.0035/次
- [代币历史价格](https://okdata.online/zh/apis/crypto/prices/history/)：$0.0035/次 · 每页约 30 条结果
- [代币供应量](https://okdata.online/zh/apis/crypto/supply/get/)：$0.022/次
- [代币上线交易所](https://okdata.online/zh/apis/crypto/listings/get/)：$0.022/次
- [加密货币新闻](https://okdata.online/zh/apis/crypto/news/list/)：$0.012/次 · 每页约 20 条结果
- [代币流通量历史](https://okdata.online/zh/apis/crypto/supply/history/)：$0.022/次 · 每页约 90 条结果
