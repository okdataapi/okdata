# Chinese company registration API

> A Chinese company's business registration by name or unified social credit code: credit code, status, type, legal representative, registered capital, founding and approval dates, registering authority, industry, address and business scope.

Canonical page: https://okdata.online/apis/company/get/registration/

- **Endpoint**: `GET /v1/company/get/registration`
- **ID**: `company.get.registration`
- **Price**: $0.028 per call
- **Returns**: one Company object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.028 and returns one company. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `company` | string | yes |  | Full company name or the 18-character unified social credit code. (e.g. `腾讯科技（深圳）有限公司`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Company](https://okdata.online/docs/objects/company/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The unified social credit code (统一社会信用代码). |
| `name` | string | The registered name. |
| `former_names` | string[] | Names it was registered under before. |
| `english_name` | string \| null | English name, where registered. |
| `status` | string \| null | Registration status, in Chinese as the registry gives it. |
| `type` | string \| null | Company type, in Chinese. |
| `legal_representative` | string \| null | The legal representative (法定代表人). |
| `registered_capital` | string \| null | Registered capital as the registry writes it. |
| `founded_at` | string \| null | Date founded (ISO). |
| `term_end` | string \| null | End of the business term; null when open-ended. |
| `approved_at` | string \| null | Date of the last approval (核准日期). |
| `registration_authority` | string \| null | The registering authority. |
| `registration_number` | string \| null | Registration number (注册号). |
| `organization_code` | string \| null | Organization code (组织机构代码). |
| `tax_number` | string \| null | Taxpayer number. |
| `industry` | string \| null | Industry, in Chinese. |
| `province` | string \| null | Province. |
| `city` | string \| null | City. |
| `district` | string \| null | District. |
| `address` | string \| null | Registered address. |
| `business_scope` | string \| null | Business scope as registered. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/company/get/registration" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=腾讯科技（深圳）有限公司'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company/get/registration",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "腾讯科技（深圳）有限公司"},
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
const url = new URL('https://api.okdata.online/v1/company/get/registration');
url.searchParams.set('company', "腾讯科技（深圳）有限公司");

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
    "capability": "company.get.registration",
    "company": "腾讯科技（深圳）有限公司"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Chinese company registration and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "91440300MA5XXXXXXX",
      "name": "深圳市示例科技有限公司",
      "former_names": [],
      "english_name": null,
      "status": "存续",
      "type": "有限责任公司",
      "legal_representative": "张三",
      "registered_capital": "100万人民币",
      "founded_at": "2020-05-12T00:00:00+08:00",
      "term_end": null,
      "approved_at": "2024-03-01T00:00:00+08:00",
      "registration_authority": "深圳市市场监督管理局",
      "registration_number": "440301000000000",
      "organization_code": "MA5XXXXXX",
      "tax_number": "91440300MA5XXXXXXX",
      "industry": "软件和信息技术服务业",
      "province": "广东省",
      "city": "深圳市",
      "district": "南山区",
      "address": "深圳市南山区粤海街道示例路 1 号",
      "business_scope": "计算机软件开发；信息技术咨询服务。"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "company.get.registration",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Chinese company registration API cost?

One call costs $0.028 and returns one company. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Chinese companies account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Chinese companies; nothing is fetched with your own Chinese companies account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Chinese companies does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Chinese companies endpoints

- [Website ICP filing](https://okdata.online/apis/company/get/icp/): $0.016 per call
- [App ICP filings by company](https://okdata.online/apis/company/app_filings/list/): $0.028 per call · about 20 results per page
