# Yahoo Finance 个股新闻 API

> 按代码取 Yahoo Finance 上该股票的最新新闻，从新到旧：标题、链接、媒体和发布时间，开头几句在 ext.summary。

网页版：https://okdata.online/zh/apis/yahoo_finance/news/list/

- **接口**：`GET /v1/yahoo_finance/list/news`
- **ID**：`yahoo_finance.list.news`
- **价格**：$0.0035/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，NewsArticle 对象）
- **状态**：预览
- **适合**：内容调研、竞品监控

## 价格

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | Yahoo Finance 写法的代码：AAPL、BRK-B、0700.HK、^GSPC、BTC-USD、EURUSD=X。不支持按公司名查。（例：`AAPL`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [NewsArticle](https://okdata.online/zh/docs/objects/news_article/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 在列表里的位置，从 1 开始。 |
| `title` | string | 标题。 |
| `url` | string | 文章地址。 |
| `source` | string \| null | 媒体名称。 |
| `authors` | string[] \| null | 作者（Google 列出的话）。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC。 |
| `thumbnail_url` | string \| null | 缩略图。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/yahoo_finance/list/news" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=AAPL'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/yahoo_finance/list/news",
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
const url = new URL('https://api.okdata.online/v1/yahoo_finance/list/news');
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
    "capability": "yahoo_finance.list.news",
    "id": "AAPL"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Yahoo Finance 个股新闻」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "Apple suppliers ramp up output ahead of the spring launch",
        "url": "https://finance.yahoo.com/news/apple-suppliers-ramp-output-140312345.html",
        "source": "Example Wire",
        "authors": null,
        "published_at": "2026-12-21T14:03:12Z",
        "thumbnail_url": null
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
    "capability": "yahoo_finance.list.news",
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

### Yahoo Finance 个股新闻接口多少钱？

每次调用 $0.0035，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.35。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [Yahoo Finance 历史行情](https://okdata.online/zh/apis/yahoo_finance/prices/history/)：$0.0035/次 · 每页约 21 条结果
- [Yahoo Finance 财务报表](https://okdata.online/zh/apis/yahoo_finance/financials/list/)：$0.0035/次 · 每页约 16 条结果
- [Yahoo Finance 分析师评级](https://okdata.online/zh/apis/yahoo_finance/analyst_ratings/list/)：$0.0035/次 · 每页约 100 条结果
- [Yahoo Finance 期权链](https://okdata.online/zh/apis/yahoo_finance/options/list/)：$0.0035/次 · 每页约 80 条结果
- [Yahoo Finance 榜单](https://okdata.online/zh/apis/yahoo_finance/tickers/trending/)：$0.0035/次 · 每页约 10 条结果
