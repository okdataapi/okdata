# Weidian shop API

> One Weidian shop's public profile: name, link, logo, location and the tags buyers gave it; ext has the cover picture, the shop's notice, when it opened and how many buyers gave each tag. Phone numbers, WeChat IDs and addresses in the notice are taken out.

Canonical page: https://okdata.online/apis/weidian/shops/get/

- **Endpoint**: `GET /v1/weidian/get/shop`
- **ID**: `weidian.get.shop`
- **Price**: $0.012 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The shop ID or its weidian.com link. (e.g. `1291401858`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Shop](https://okdata.online/docs/objects/shop/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Shop or supplier ID: the seller ID on Taobao, the member ID (b2b-…) on 1688. |
| `url` | string \| null | Shop page. |
| `name` | string | Shop or company name. |
| `logo_url` | string \| null | Shop logo. |
| `location` | string \| null | Where it is, as the marketplace shows it. |
| `followers` | integer \| null | People who follow or saved the shop. |
| `ratings` | object \| null | The marketplace's ratings for the shop, by the name it shows, as numbers (5.0, 4.7). |
| `tags` | string[] \| null | Labels the marketplace puts on the shop: factory, flagship, years on the platform, services. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/weidian/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1291401858'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weidian/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1291401858"},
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
const url = new URL('https://api.okdata.online/v1/weidian/get/shop');
url.searchParams.set('id', "1291401858");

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
    "capability": "weidian.get.shop",
    "id": "1291401858"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Weidian shop and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1291401858",
      "url": "https://weidian.com/?userid=1291401858",
      "name": "外贸家居小店",
      "logo_url": "https://si.geilicdn.com/example-logo.jpg",
      "location": "中国-浙江-杭州",
      "followers": null,
      "ratings": null,
      "tags": [
        "值得信赖",
        "货真价实"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "weidian.get.shop",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### How much does the Weidian shop API cost?

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Weidian (微店) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Weidian (微店); nothing is fetched with your own Weidian (微店) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Weidian (微店) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Weidian (微店) endpoints

- [Weidian product](https://okdata.online/apis/weidian/products/get/): $0.0025 per call
- [Weidian product reviews](https://okdata.online/apis/weidian/products/reviews/list/): $0.045 per call · about 20 reviews per page
- [Weidian shop products](https://okdata.online/apis/weidian/shops/products/list/): $0.022 per call · about 20 products per page
