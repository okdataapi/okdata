# Shopee 搜索联想词 API

> 在某个 Shopee 站点的搜索框输入时它给出的联想词，约 10 个，按 Shopee 的顺序，每个带搜索链接。只有词，没有搜索量。请用该站点的语言输入；同一个词的联想大约每小时更新一次。

网页版：https://okdata.online/zh/apis/shopee/suggestions/list/

- **接口**：`GET /v1/shopee/list/search_suggestions`
- **ID**：`shopee.list.search_suggestions`
- **价格**：$0.0025/次 · 每页约 10 条榜单
- **返回**：一页约 10 条榜单（`data.items`，Trend 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.0025，返回一页，约 10 条榜单。抓 1,000 条榜单大约要 100 次调用，合计 $0.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 已经输入的内容，1 到 120 个字符。（例：`phone case`） |
| `country` | string: id / tw / th / my / sg / ph / vn / br / mx | 否 | `id` | Shopee 站点：id（印度尼西亚，默认）、tw、th、my、sg、ph、vn、br 或 mx。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Trend](https://okdata.online/zh/docs/objects/trend/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `rank` | integer | 榜单排名，1 为第一。 |
| `name` | string | 话题或搜索词。 |
| `heat` | number \| null | 平台给出的热度值，各平台口径不同。 |
| `url` | string \| null | 话题页链接（有的话）。 |
| `platform` | string | 条目来自哪个平台的榜单，比如 weibo；全网热榜（all.trends.list）靠它区分来源。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/shopee/list/search_suggestions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=phone case'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/shopee/list/search_suggestions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "phone case"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["heat"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/shopee/list/search_suggestions');
url.searchParams.set('query', "phone case");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.heat);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "shopee.list.search_suggestions",
    "query": "phone case"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Shopee 搜索联想词」看看现在排名前十的是什么。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "Apple Official Store iPhone",
        "heat": null,
        "url": "https://shopee.sg/search?keyword=Apple%20Official%20Store%20iPhone",
        "platform": "shopee"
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
    "capability": "shopee.list.search_suggestions",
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

### Shopee 搜索联想词接口多少钱？

每次调用 $0.0025，返回一页，约 10 条榜单。抓 1,000 条榜单大约要 100 次调用，合计 $0.25。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要Shopee 虾皮账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Shopee 虾皮上的公开数据，不会用到你自己的Shopee 虾皮账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Shopee 虾皮不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Shopee 虾皮的其他接口

- [Shopee 商品搜索](https://okdata.online/zh/apis/shopee/products/search/)：$0.016/次 · 每页约 20 个商品
- [Shopee 商品详情](https://okdata.online/zh/apis/shopee/products/get/)：$0.0035/次
- [Shopee 商品评价](https://okdata.online/zh/apis/shopee/products/reviews/list/)：$0.035/次 · 每页约 20 条评价
- [Shopee 店铺资料](https://okdata.online/zh/apis/shopee/shops/get/)：$0.0025/次
- [Shopee 店铺商品](https://okdata.online/zh/apis/shopee/shops/products/list/)：$0.0035/次 · 每页约 20 个商品
- [Shopee 热门搜索](https://okdata.online/zh/apis/shopee/trends/list/)：$0.0025/次 · 每页约 35 条榜单
- [Shopee 各规格评价数](https://okdata.online/zh/apis/shopee/products/reviews/variants/list/)：$0.075/次 · 每页约 200 条结果
- [Shopee 店铺分类](https://okdata.online/zh/apis/shopee/shops/categories/list/)：$0.075/次 · 每页约 50 条结果
- [Shopee 限时抢购](https://okdata.online/zh/apis/shopee/flash_sales/list/)：$0.035/次 · 每页约 16 个商品
- [Shopee 官方店名录（Shopee Mall）](https://okdata.online/zh/apis/shopee/shops/official/list/)：$0.06/次 · 每页约 100 条结果
