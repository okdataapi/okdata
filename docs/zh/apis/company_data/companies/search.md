# 按描述搜公司 API

> 用一句话描述要找的公司（如「爱尔兰的支付基础设施公司」，用英文写效果最好），最多返回 10 家：名称、域名、简介、成立年份、总部、员工人数和累计融资额（funding_usd），最近一轮融资在 ext.latest_round。

网页版：https://okdata.online/zh/apis/company_data/companies/search/

- **接口**：`GET /v1/company_data/search/companies`
- **ID**：`company_data.search.companies`
- **价格**：$0.007/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，CompanyProfile 对象）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 一句话描述要找的公司，最多 500 个字符；用英文效果最好。（例：`payment infrastructure companies in Ireland`） |
| `country` | string | 否 |  | 只看总部在这个国家的公司，两位国家代码（US、GB、IE 等）。（例：`IE`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [CompanyProfile](https://okdata.online/zh/docs/objects/company_profile/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 传给该平台其他接口的值：公司的域名。 |
| `rank` | integer \| null | 在榜单或列表里的位置，从 1 开始；按代码查询时为 null。 |
| `name` | string | 公司或品牌名称。 |
| `domain` | string \| null | 公司官网的域名。 |
| `description` | string \| null | 公司简介：做什么，用公司自己的说法。 |
| `industry` | string \| null | 所属行业，用来源的叫法。 |
| `type` | string \| null | 公司类型：private（私营）、public（上市）等，用来源的说法。 |
| `employees` | integer \| null | 员工人数（有的话）。 |
| `size` | string \| null | 员工规模区间，用来源的写法，如 1001-5000。 |
| `founded` | integer \| null | 成立年份。 |
| `country` | string \| null | 总部所在国家，两位代码（US、IE 等）。 |
| `city` | string \| null | 总部所在城市。 |
| `address` | string \| null | 总部街道地址（有的话）。 |
| `logo_url` | string \| null | 公司 logo 的链接（有的话）。 |
| `links` | object \| null | 公司在其他网站上的官方主页，按网站：linkedin、x、facebook、instagram、youtube、github、crunchbase 等。 |
| `funding_usd` | number \| null | 累计融资额，美元（已知的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/company_data/search/companies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=payment infrastructure companies in Ireland'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company_data/search/companies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "payment infrastructure companies in Ireland"},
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
const url = new URL('https://api.okdata.online/v1/company_data/search/companies');
url.searchParams.set('query', "payment infrastructure companies in Ireland");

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
    "capability": "company_data.search.companies",
    "query": "payment infrastructure companies in Ireland"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「按描述搜公司」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "stripe.com",
        "rank": null,
        "name": "Stripe",
        "domain": "stripe.com",
        "description": "Stripe provides financial infrastructure for businesses of all sizes.",
        "industry": "Finance",
        "type": "private",
        "employees": null,
        "size": "5001-10000",
        "founded": 2010,
        "country": "US",
        "city": "San Francisco",
        "address": null,
        "logo_url": null,
        "links": {
          "linkedin": "https://www.linkedin.com/company/stripe",
          "x": "https://twitter.com/stripe",
          "github": "https://github.com/stripe"
        },
        "funding_usd": null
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
    "capability": "company_data.search.companies",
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

### 按描述搜公司接口多少钱？

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.007 的调用。

### 需要全球企业数据账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是全球企业数据上的公开数据，不会用到你自己的全球企业数据账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 全球企业数据不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 全球企业数据的其他接口

- [按域名查企业概况](https://okdata.online/zh/apis/company_data/companies/get/)：$0.022/次
- [公司的同行与竞争对手](https://okdata.online/zh/apis/company_data/companies/related/)：$0.045/次 · 每页约 10 条结果
- [品牌检索](https://okdata.online/zh/apis/company_data/brands/search/)：$0.0025/次 · 每页约 10 条结果
