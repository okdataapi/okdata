# App ICP filings by company API

> The apps a Chinese company has on public app stores and the ICP filing number of each, by the company's full registered name, up to 20 in one answer: the app's name (site_name), its filing number (icp_number, where the store shows it) and the company that filed it (owner), with domain left empty; ext has the package name, the company that publishes it on the store, whether the filer is another company than the one asked about, when the app was last updated (not the filing date) and the main filing number. An app held by a subsidiary is found under the subsidiary's full name. Name up to 5 of the company's brands or apps in brand to find more: with the full name alone, the main app is found for about half of companies. When nothing is found, the answer names similar companies to try; that does not mean the company has no filing. Filing dates and mini programs are not included. A call takes from a few seconds to over a minute.

Canonical page: https://okdata.online/apis/company/app_filings/list/

- **Endpoint**: `GET /v1/company/list/app_filings`
- **ID**: `company.list.app_filings`
- **Price**: $0.028 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, IcpRecord objects)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.028 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `company` | string | yes |  | The company's full registered name in Chinese, as on its business licence, 4 to 60 characters; short, group and English names are not matched. (e.g. `杭州网易云音乐科技有限公司`) |
| `brand` | string | no |  | Up to 5 of its brand or app names, separated by commas, each up to 30 characters, such as 微信,QQ: they find more of its apps. (e.g. `网易云音乐`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [IcpRecord](https://okdata.online/docs/objects/icp_record/).

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain asked about; empty for an app's filing (its package name is in ext). |
| `icp_number` | string \| null | The filing number. |
| `site_name` | string \| null | Site or app name as filed. |
| `owner` | string \| null | Who filed it, as the registry shows it. |
| `owner_type` | string \| null | Owner type: 企业, 个人, 事业单位… |
| `approved_at` | string \| null | When the filing was approved (ISO). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/company/list/app_filings" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=杭州网易云音乐科技有限公司'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company/list/app_filings",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "杭州网易云音乐科技有限公司"},
    timeout=160,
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
const url = new URL('https://api.okdata.online/v1/company/list/app_filings');
url.searchParams.set('company', "杭州网易云音乐科技有限公司");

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
    "capability": "company.list.app_filings",
    "company": "杭州网易云音乐科技有限公司"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use App ICP filings by company and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "domain": "",
        "icp_number": "浙ICP备15006616号-14A",
        "site_name": "网易云音乐",
        "owner": "杭州乐读科技有限公司",
        "owner_type": null,
        "approved_at": null,
        "ext": {
          "package_name": "com.netease.cloudmusic",
          "publisher": "杭州乐读科技有限公司",
          "filer_differs": true,
          "app_updated_at": "2026-12-28T10:04:40.000Z",
          "main_number": "浙ICP备15006616号"
        }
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
    "capability": "company.list.app_filings",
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

### How much does the App ICP filings by company API cost?

One call costs $0.028 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Chinese companies account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Chinese companies; nothing is fetched with your own Chinese companies account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Chinese companies does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Chinese companies endpoints

- [Chinese company registration](https://okdata.online/apis/company/get/registration/): $0.028 per call
- [Website ICP filing](https://okdata.online/apis/company/get/icp/): $0.016 per call
