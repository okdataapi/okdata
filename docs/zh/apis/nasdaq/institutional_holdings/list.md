# Nasdaq 机构持仓 API

> 按代码取美股上市公司在 Nasdaq 上的机构持仓：先是汇总（report 为 ownership）：机构持股比例、总股本和机构持股数、持仓美元市值，以及增持、减持、不变、新进、清仓的机构数和对应股数。再是前 20 大持股机构（report 为 holder）：每家基金或公司的持股数、较上次申报的变化、美元市值，持仓所属日期在 period_end。

网页版：https://okdata.online/zh/apis/nasdaq/institutional_holdings/list/

- **接口**：`GET /v1/nasdaq/list/institutional_holdings`
- **ID**：`nasdaq.list.institutional_holdings`
- **价格**：$0.016/次 · 每页约 21 条结果
- **返回**：一页约 21 条结果（`data.items`，FinancialReport 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.016，返回一页，约 21 条结果。抓 1,000 条结果大约要 48 次调用，合计 $0.768。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 美股代码：AAPL、MSFT、BRK.B。不支持按公司名查。（例：`AAPL`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [FinancialReport](https://okdata.online/zh/docs/objects/financial_report/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `symbol` | string | 股票代码；代币为符号或项目名。 |
| `report` | string | 数据类型：income_statement（利润表）、balance_sheet（资产负债表）或 cash_flow（现金流量表）；关键指标的一个分组（valuation、ratios、dividends 等）；earnings（每股收益）；recommendations（评级分布）或 rating_change（评级调整）；ownership（机构持股概况）或 holder（持股机构）；代币为 supply（供应量）或 listings（上线交易所）。 |
| `name` | string \| null | 不是公司本身时的数据来源方：评级调整为分析机构，持股为持股机构。 |
| `period` | string \| null | 来源标注的期间：报表为 12M（年度）或 3M（季度），季度如 Dec 2025，评级分布 0m 为本月、-1m 为上月。 |
| `period_end` | string \| null | 期末日期，或报告、申报日期（YYYY-MM-DD）；评级调整为调整时间（ISO 8601，UTC）。 |
| `currency` | string \| null | 金额的货币，ISO 4217 代码。 |
| `values` | object | 各项数据，按名称；数值为数字（百分比写作 34.2 表示 34.2%），其他为文字；各接口说明里列出名称。 |
| `summary` | string \| null | 概括这组数据的一句话（来源给出时）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/nasdaq/list/institutional_holdings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/nasdaq/list/institutional_holdings",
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
const url = new URL('https://api.okdata.online/v1/nasdaq/list/institutional_holdings');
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
    "capability": "nasdaq.list.institutional_holdings",
    "id": "AAPL"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Nasdaq 机构持仓」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "AAPL",
        "report": "holder",
        "name": "Example Capital Management LLC",
        "period": null,
        "period_end": "2026-09-30",
        "currency": "USD",
        "values": {
          "shares": 1520000000,
          "change_shares": 4100000,
          "change_pct": 0.27,
          "value_usd": 414000000000
        },
        "summary": null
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
    "capability": "nasdaq.list.institutional_holdings",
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

### Nasdaq 机构持仓接口多少钱？

每次调用 $0.016，返回一页，约 21 条结果。抓 1,000 条结果大约要 48 次调用，合计 $0.768。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.016 的调用。

### 需要Nasdaq 纳斯达克账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Nasdaq 纳斯达克上的公开数据，不会用到你自己的Nasdaq 纳斯达克账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Nasdaq 纳斯达克不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Nasdaq 纳斯达克的其他接口

- [Nasdaq 每股收益](https://okdata.online/zh/apis/nasdaq/earnings/list/)：$0.016/次 · 每页约 8 条结果
