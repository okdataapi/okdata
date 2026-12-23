# XING 职位详情 API

> 按链接取一个 XING 职位：职位名、公司及其主页、地点和国家、薪资范围、用工类型、职级、职能和行业、远程方式（ext.remote_option）、公司规模、关键词、语言、发布和截止日期，以及完整描述（已去掉邮箱和电话）。

网页版：https://okdata.online/zh/apis/xing/jobs/get/

- **接口**：`GET /v1/xing/get/job`
- **ID**：`xing.get.job`
- **价格**：$0.0035/次
- **返回**：一个 Job 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 职位的 XING 链接，和 xing.search.jobs 结果里的 url 一样。（例：`https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530`） |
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
curl -G "https://api.okdata.online/v1/xing/get/job" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xing/get/job",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"},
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
const url = new URL('https://api.okdata.online/v1/xing/get/job');
url.searchParams.set('url', "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530");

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
    "capability": "xing.get.job",
    "url": "https://www.xing.com/jobs/bietigheim-bissingen-senior-berater-sap-mm-wm-159497530"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「XING 职位详情」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "159649381.8ff46c",
      "url": "https://www.xing.com/jobs/berlin-quereinsteiger-data-engineer-159649381",
      "title": "Quereinsteiger Data Engineer (m/w/d)",
      "company_id": null,
      "company_name": "StackFuel GmbH",
      "company_url": "https://www.linkedin.com/company/amazon-web-services",
      "location": "Berlin",
      "country": "US",
      "employment_type": "Full-time",
      "seniority": "Mid-Senior level",
      "remote": null,
      "posted_at": "2026-11-21T00:00:00Z",
      "applicants": 48,
      "salary_min": 41000,
      "salary_max": 61500,
      "salary_currency": "EUR",
      "salary_period": "year",
      "description": "As a Data Engineer you will enable data-driven decision making."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "xing.get.job",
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

### XING 职位详情接口多少钱？

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要XING账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是XING上的公开数据，不会用到你自己的XING账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### XING不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## XING的其他接口

- [XING 职位搜索](https://okdata.online/zh/apis/xing/jobs/search/)：$0.0035/次 · 每页约 20 条结果
- [XING 公司主页](https://okdata.online/zh/apis/xing/companies/get/)：$0.0035/次
