# LinkedIn 公司职位 API

> 公司在 LinkedIn 上在招的职位，可按关键词和地点筛选，字段同职位搜索。

网页版：https://okdata.online/zh/apis/linkedin/companies/jobs/list/

- **接口**：`GET /v1/linkedin/companies/jobs/list`
- **ID**：`linkedin.companies.jobs.list`
- **价格**：$0.075/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，Job 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.075，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $7.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `company` | string | 是 |  | 公司：公司别名（linkedin.com/company/ 后面那段）或公司主页链接。（例：`microsoft`） |
| `query` | string | 否 |  | 只看包含这些词的职位。（例：`engineer`） |
| `location` | string | 否 |  | 地点，和在 LinkedIn 上输入的一样（城市、地区或国家）。（例：`United States`） |
| `posted_within` | string: all / today / 3days / week / month | 否 | `all` | 只看这段时间内发布的职位。 |
| `sort` | string: relevance / date | 否 | `relevance` | 相关度（默认）或最新发布。 |
| `remote_only` | boolean | 否 | `false` | 只看远程职位。 |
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
curl -G "https://api.okdata.online/v1/linkedin/companies/jobs/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=microsoft'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/linkedin/companies/jobs/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "microsoft"},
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
const url = new URL('https://api.okdata.online/v1/linkedin/companies/jobs/list');
url.searchParams.set('company', "microsoft");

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
    "capability": "linkedin.companies.jobs.list",
    "company": "microsoft"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「LinkedIn 公司职位」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "4493232607",
        "url": "https://www.linkedin.com/jobs/view/4493232607/",
        "title": "Data Engineer",
        "company_id": "2382910",
        "company_name": "Amazon Web Services (AWS)",
        "company_url": "https://www.linkedin.com/company/amazon-web-services",
        "location": "Herndon, VA",
        "country": "US",
        "employment_type": "Full-time",
        "seniority": "Mid-Senior level",
        "remote": null,
        "posted_at": "2026-11-21T00:00:00Z",
        "applicants": 48,
        "salary_min": null,
        "salary_max": null,
        "salary_currency": null,
        "salary_period": null,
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
    "capability": "linkedin.companies.jobs.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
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

### LinkedIn 公司职位接口多少钱？

每次调用 $0.075，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $7.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.075 的调用。

### 需要LinkedIn账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是LinkedIn上的公开数据，不会用到你自己的LinkedIn账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### LinkedIn不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## LinkedIn的其他接口

- [LinkedIn 职位搜索](https://okdata.online/zh/apis/linkedin/jobs/search/)：$0.075/次 · 每页约 10 条结果
- [LinkedIn 职位详情](https://okdata.online/zh/apis/linkedin/jobs/get/)：$0.075/次
- [LinkedIn 公司主页](https://okdata.online/zh/apis/linkedin/companies/get/)：$0.075/次
- [LinkedIn 公司搜索](https://okdata.online/zh/apis/linkedin/companies/search/)：$0.009/次 · 每页约 10 个账号
- [LinkedIn 公司动态](https://okdata.online/zh/apis/linkedin/companies/posts/list/)：$0.12/次 · 每页约 10 条帖子
- [LinkedIn 帖子详情](https://okdata.online/zh/apis/linkedin/posts/get/)：$0.022/次
- [LinkedIn 帖子搜索](https://okdata.online/zh/apis/linkedin/posts/search/)：$0.005/次 · 每页约 10 条帖子
- [LinkedIn 帖子评论](https://okdata.online/zh/apis/linkedin/posts/comments/list/)：$0.12/次 · 每页约 10 条评论
- [LinkedIn 广告库搜索](https://okdata.online/zh/apis/linkedin/ads/search/)：$0.005/次 · 每页约 24 条广告
- [LinkedIn 广告详情](https://okdata.online/zh/apis/linkedin/ads/get/)：$0.005/次
- [LinkedIn 视频字幕](https://okdata.online/zh/apis/linkedin/posts/transcript/get/)：$0.005/次
- [LinkedIn 个人帖子](https://okdata.online/zh/apis/linkedin/users/posts/list/)：$0.12/次 · 每页约 20 条帖子
