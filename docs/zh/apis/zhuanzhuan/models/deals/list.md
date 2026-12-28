# 转转机型成交记录 API

> 转转上某个机型最近的成交记录，一次最多 40 条，从新到旧：买家付的价格（price，元）、这台的成色等级和配置（name，如 95B 128G 国行）、成交时间（at：「15分钟前」精确到分钟，「今天」「2天前」取北京时间当天零点；ext.time_label 是页面原文）和图片。不提供买家信息。

网页版：https://okdata.online/zh/apis/zhuanzhuan/models/deals/list/

- **接口**：`GET /v1/zhuanzhuan/list/model_deals`
- **ID**：`zhuanzhuan.list.model_deals`
- **价格**：$0.06/次 · 每页约 40 条结果
- **返回**：一页约 40 条结果（`data.items`，PricePoint 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.06，返回一页，约 40 条结果。抓 1,000 条结果大约要 25 次调用，合计 $1.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 机型 ID，即 zhuanzhuan.search.models 或商品的 ext.model_id。（例：`129387`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/zhuanzhuan/list/model_deals" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=129387'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/list/model_deals",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "129387"},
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
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/list/model_deals');
url.searchParams.set('id', "129387");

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
    "capability": "zhuanzhuan.list.model_deals",
    "id": "129387"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「转转机型成交记录」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "symbol": "129387",
        "name": "95B 128G 国行",
        "at": "2026-12-24T04:36:51Z",
        "price": 2268,
        "open": null,
        "high": null,
        "low": null,
        "volume": null,
        "side": "buy",
        "currency": "CNY"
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
    "capability": "zhuanzhuan.list.model_deals",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### 转转机型成交记录接口多少钱？

每次调用 $0.06，返回一页，约 40 条结果。抓 1,000 条结果大约要 25 次调用，合计 $1.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要转转账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是转转上的公开数据，不会用到你自己的转转账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 转转不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 转转的其他接口

- [转转官方验商品搜索](https://okdata.online/zh/apis/zhuanzhuan/products/search/)：$0.06/次 · 每页约 16 个商品
- [转转商品详情和验机报告](https://okdata.online/zh/apis/zhuanzhuan/products/get/)：$0.035/次
- [转转卖家主页](https://okdata.online/zh/apis/zhuanzhuan/sellers/get/)：$0.012/次
- [转转卖家在售商品](https://okdata.online/zh/apis/zhuanzhuan/sellers/products/list/)：$0.06/次 · 每页约 16 个商品
- [转转回收机型搜索](https://okdata.online/zh/apis/zhuanzhuan/models/search/)：$0.06/次 · 每页约 50 条结果
- [转转机型二手行情](https://okdata.online/zh/apis/zhuanzhuan/models/prices/history/)：$0.035/次 · 每页约 2 条结果
- [转转机型买家评价](https://okdata.online/zh/apis/zhuanzhuan/models/reviews/list/)：$0.035/次 · 每页约 23 条评价
- [转转黄金回收价](https://okdata.online/zh/apis/zhuanzhuan/gold/price/get/)：$0.035/次
- [转转搜索热词](https://okdata.online/zh/apis/zhuanzhuan/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [转转机型验机记录](https://okdata.online/zh/apis/zhuanzhuan/models/inspections/list/)：$0.06/次 · 每页约 40 条结果
- [转转回收成交记录](https://okdata.online/zh/apis/zhuanzhuan/trade_in/deals/list/)：$0.06/次 · 每页约 10 条结果
- [转转回收行情](https://okdata.online/zh/apis/zhuanzhuan/trade_in/market/list/)：$0.06/次 · 每页约 20 条结果
- [转转回收价目表](https://okdata.online/zh/apis/zhuanzhuan/trade_in/prices/list/)：$0.06/次 · 每页约 4000 条结果
- [转转机型回收参考价](https://okdata.online/zh/apis/zhuanzhuan/trade_in/quote/get/)：$0.035/次
- [转转回收热门机型榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/models/trending/)：$0.06/次 · 每页约 10 条结果
- [转转回收瑕疵影响榜](https://okdata.online/zh/apis/zhuanzhuan/trade_in/defects/list/)：$0.06/次 · 每页约 8 条结果
- [转转热销机型榜](https://okdata.online/zh/apis/zhuanzhuan/bestsellers/list/)：$0.06/次 · 每页约 20 条结果
- [转转新上架商品](https://okdata.online/zh/apis/zhuanzhuan/products/new/list/)：$0.06/次 · 每页约 10 个商品
- [转转同款在售](https://okdata.online/zh/apis/zhuanzhuan/products/offers/list/)：$0.06/次 · 每页约 10 个商品
- [转转品类、品牌和机型](https://okdata.online/zh/apis/zhuanzhuan/categories/list/)：$0.007/次 · 每页约 100 条结果
