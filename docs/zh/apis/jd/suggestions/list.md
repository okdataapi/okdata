# 京东搜索联想词 API

> 在京东搜索框输入一个词时它给出的联想，一般约 13 个，按京东的顺序，每个带搜索链接。只有词，没有搜索量。

网页版：https://okdata.online/zh/apis/jd/suggestions/list/

- **接口**：`GET /v1/jd/list/search_suggestions`
- **ID**：`jd.list.search_suggestions`
- **价格**：$0.007/次 · 每页约 13 条榜单
- **返回**：一页约 13 条榜单（`data.items`，Trend 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.007，返回一页，约 13 条榜单。抓 1,000 条榜单大约要 77 次调用，合计 $0.539。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 已经输入的内容，1 到 80 个字。（例：`牙膏`） |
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
curl -G "https://api.okdata.online/v1/jd/list/search_suggestions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=牙膏'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/list/search_suggestions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "牙膏"},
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
const url = new URL('https://api.okdata.online/v1/jd/list/search_suggestions');
url.searchParams.set('query', "牙膏");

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
    "capability": "jd.list.search_suggestions",
    "query": "牙膏"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「京东搜索联想词」看看现在排名前十的是什么。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "first snow",
        "heat": 4821000,
        "url": "https://example.com/trend/first-snow",
        "platform": "jd"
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
    "capability": "jd.list.search_suggestions",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### 京东搜索联想词接口多少钱？

每次调用 $0.007，返回一页，约 13 条榜单。抓 1,000 条榜单大约要 77 次调用，合计 $0.539。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.007 的调用。

### 需要京东账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是京东上的公开数据，不会用到你自己的京东账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 京东不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 京东的其他接口

- [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/)：$0.06/次 · 每页约 48 个商品
- [京东商品详情](https://okdata.online/zh/apis/jd/products/get/)：$0.15/次
- [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/)：$0.06/次
- [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/)：$0.48/次 · 每页约 1 个商品
- [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/)：$0.075/次 · 每页约 24 个商品
- [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/)：$0.007/次 · 每页约 14 条榜单
- [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/)：$0.007/次 · 每页约 233 条结果
- [京东店铺信息](https://okdata.online/zh/apis/jd/shops/get/)：$0.005/次
- [京东商品问答](https://okdata.online/zh/apis/jd/products/questions/list/)：$0.005/次 · 每页约 10 条评论
- [京东问题的全部回答](https://okdata.online/zh/apis/jd/questions/answers/list/)：$0.005/次 · 每页约 10 条评论
- [京东商品评价概览](https://okdata.online/zh/apis/jd/products/review_summary/get/)：$0.035/次
- [京东商品评价](https://okdata.online/zh/apis/jd/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
