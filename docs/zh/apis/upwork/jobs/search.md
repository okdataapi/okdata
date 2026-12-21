# Upwork 职位搜索 API

> 按关键词搜 Upwork 上的外包职位，每页 20 条：标题、描述、固定预算或时薪区间、计费方式、经验要求、周期、已有投标数、技能标签和发布时间；平台显示时还有客户所在国家、累计花费、评分和付款认证。不含客户姓名和联系方式。

网页版：https://okdata.online/zh/apis/upwork/jobs/search/

- **接口**：`GET /v1/upwork/search/jobs`
- **ID**：`upwork.search.jobs`
- **价格**：$0.0035/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，Job 对象）
- **状态**：预览
- **适合**：选品定价、热点研究

## 价格

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`Python automation`） |
| `job_type` | string: hourly / fixed_price | 否 |  | 只看按时计费（hourly）或固定总价（fixed_price）的。 |
| `experience_level` | string: entry_level / intermediate_level / expert_level | 否 |  | 只看要求这个经验等级的。 |
| `sort` | string: relevance / newest / oldest | 否 | `relevance` | relevance（相关度，默认）、newest（最新）或 oldest（最早）。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Job](https://okdata.online/zh/docs/objects/job/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 职位 ID，linkedin.jobs.get 直接用它。 |
| `url` | string | 职位页面地址。 |
| `title` | string | 职位名称。 |
| `company_id` | string \| null | 雇主公司 ID。 |
| `company_name` | string \| null | 雇主公司名称。 |
| `company_url` | string \| null | 雇主公司主页。 |
| `location` | string \| null | 工作地点，职位原文。 |
| `country` | string \| null | ISO 国家代码（有的话）。 |
| `employment_type` | string \| null | 全职、兼职、合同等，职位原文。 |
| `seniority` | string \| null | 资历级别，职位原文。 |
| `remote` | boolean \| null | 是否远程；职位没写时为 null。 |
| `posted_at` | string \| null | 发布时间，ISO 8601，UTC（常只精确到天）。 |
| `applicants` | integer \| null | 已申请人数（有显示的话）。 |
| `salary_min` | number \| null | 薪资下限（有的话）。 |
| `salary_max` | number \| null | 薪资上限（有的话）。 |
| `salary_currency` | string \| null | 薪资币种。 |
| `salary_period` | string \| null | 薪资周期：小时、月、年等。 |
| `description` | string \| null | 职位描述；结果里没带时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/upwork/search/jobs" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Python automation'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/upwork/search/jobs",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "Python automation"},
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
const url = new URL('https://api.okdata.online/v1/upwork/search/jobs');
url.searchParams.set('query', "Python automation");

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
    "capability": "upwork.search.jobs",
    "query": "Python automation"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Upwork 职位搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "~022133104508240591145",
        "url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/",
        "title": "Python Developer for AI Projects",
        "company_id": null,
        "company_name": null,
        "company_url": null,
        "location": "India",
        "country": "IN",
        "employment_type": "part_time",
        "seniority": "intermediate",
        "remote": null,
        "posted_at": "2026-11-21T00:00:00Z",
        "applicants": 48,
        "salary_min": 7,
        "salary_max": 30,
        "salary_currency": "USD",
        "salary_period": "hour",
        "description": "As a Data Engineer you will enable data-driven decision making."
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "upwork.search.jobs",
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

### Upwork 职位搜索接口多少钱？

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Upwork账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Upwork上的公开数据，不会用到你自己的Upwork账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Upwork不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Upwork的其他接口

- [Upwork 项目详情](https://okdata.online/zh/apis/upwork/jobs/get/)：$0.0025/次
