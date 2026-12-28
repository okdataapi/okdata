# Trendyol 每日价格走势 API

> 一个 Trendyol 商品到今天为止的每日价格（里拉），取 Trendyol 默认展示的卖家：最新价、期间最低价和最高价，以及每天的价格（history），覆盖最近 11、15 或 31 天，即商品页上"10、14 或 30 天最低价"标签背后的那段时间；ext.change_percent 是这段时间的涨跌幅。不扣优惠券和满减。只有售价低于划线价的商品才有价格走势，其他商品返回 not_found。

网页版：https://okdata.online/zh/apis/trendyol/products/prices/history/

- **接口**：`GET /v1/trendyol/history/product_prices`
- **ID**：`trendyol.history.product_prices`
- **价格**：$0.035/次
- **返回**：一个 PriceQuote 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 商品编号，即 Trendyol 商品结果里的 id。id 和 url 二选一。（例：`33126417`） |
| `url` | string | 否 |  | Trendyol 商品链接（…-p-<编号>）。（例：`https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [PriceQuote](https://okdata.online/zh/docs/objects/price_quote/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 所报价的对象：机型 ID（可传给机型相关接口），或 gold（黄金）。 |
| `name` | string | 平台显示的名称。 |
| `type` | string | deal 为成交价，listing 为在售价，trade_in 为平台回收价。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `unit` | string | 价格的计价单位：item 为每件，gram 为每克（黄金）。 |
| `price` | number \| null | 最新价格：序列里最近的一个点，或报价本身；机型回收为最高回收价，回收参考价和回收行情里为参考价（最近 4 周回收成交的加权均价）。 |
| `price_min` | number \| null | 序列覆盖期间的最低价（有给出时）。 |
| `price_max` | number \| null | 序列覆盖期间的最高价（有给出时）。 |
| `quoted_at` | string \| null | 报价时间（ISO 8601，UTC，有给出时）。 |
| `history` | QuotePoint[] | 价格走势，从早到晚：机型按周，黄金和回收行情按天；没有时为空数组。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/trendyol/history/product_prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=33126417'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/history/product_prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "33126417"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/trendyol/history/product_prices');
url.searchParams.set('id', "33126417");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "trendyol.history.product_prices",
    "id": "33126417"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Trendyol 每日价格走势」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "129387",
      "name": "iPhone 15",
      "type": "deal",
      "currency": "CNY",
      "unit": "item",
      "price": 2539,
      "price_min": 1200,
      "price_max": 6600,
      "quoted_at": null,
      "history": [
        {
          "date": "2026-12-14",
          "price": 2563,
          "price_min": 1935,
          "price_max": 5356
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "trendyol.history.product_prices",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### Trendyol 每日价格走势接口多少钱？

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要Trendyol账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Trendyol上的公开数据，不会用到你自己的Trendyol账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Trendyol不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Trendyol的其他接口

- [Trendyol 商品搜索](https://okdata.online/zh/apis/trendyol/products/search/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 商品详情](https://okdata.online/zh/apis/trendyol/products/get/)：$0.0025/次
- [Trendyol 商品各卖家报价](https://okdata.online/zh/apis/trendyol/products/offers/list/)：$0.0025/次 · 每页约 30 个商品
- [Trendyol 商品评价](https://okdata.online/zh/apis/trendyol/products/reviews/list/)：$0.022/次 · 每页约 30 条评价
- [Trendyol 搜索筛选项](https://okdata.online/zh/apis/trendyol/filters/list/)：$0.007/次 · 每页约 200 条结果
- [Trendyol 店铺资料](https://okdata.online/zh/apis/trendyol/shops/get/)：$0.009/次
- [Trendyol 店铺商品](https://okdata.online/zh/apis/trendyol/shops/products/list/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 类目和品牌商品](https://okdata.online/zh/apis/trendyol/categories/products/list/)：$0.022/次 · 每页约 36 个商品
- [Trendyol 热搜词](https://okdata.online/zh/apis/trendyol/keywords/trending/)：$0.007/次 · 每页约 10 条榜单
- [Trendyol 买了又买](https://okdata.online/zh/apis/trendyol/products/bought_together/list/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 类目榜前 100](https://okdata.online/zh/apis/trendyol/categories/rankings/list/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺商品评价](https://okdata.online/zh/apis/trendyol/shops/product_reviews/list/)：$0.007/次 · 每页约 20 条评价
- [Trendyol 类目](https://okdata.online/zh/apis/trendyol/categories/list/)：$0.007/次 · 每页约 19 条结果
- [Trendyol 商品问答](https://okdata.online/zh/apis/trendyol/products/questions/list/)：$0.012/次 · 每页约 20 条结果
- [Trendyol 相似商品](https://okdata.online/zh/apis/trendyol/products/related/)：$0.009/次 · 每页约 20 个商品
- [Trendyol 店铺服务评价](https://okdata.online/zh/apis/trendyol/shops/reviews/list/)：$0.007/次 · 每页约 20 条评价
