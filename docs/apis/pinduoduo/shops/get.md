# Pinduoduo shop details API

> One Pinduoduo shop by shop ID (mall_id) or link: name, logo, link, followers and its honour badges; ext has the description, whether it is open and has products, the units sold as the shop shows them, products on sale, years open, the service guarantees and the shop's own categories with the product count in each. Followers shown in 万 or 亿 are rounded (ext keeps the label). A closed or missing shop answers not found.

Canonical page: https://okdata.online/apis/pinduoduo/shops/get/

- **Endpoint**: `GET /v1/pinduoduo/get/shop`
- **ID**: `pinduoduo.get.shop`
- **Price**: $0.012 per call
- **Returns**: one Shop object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The shop ID (mall_id, digits: host.id in pinduoduo.list.live_rooms) or a shop link with mall_id in it. (e.g. `815566846`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/pinduoduo/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=815566846'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "815566846"},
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/get/shop');
url.searchParams.set('id', "815566846");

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
    "capability": "pinduoduo.get.shop",
    "id": "815566846"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Pinduoduo shop details and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "814569418",
      "url": "https://mobile.yangkeduo.com/mall_page.html?mall_id=814569418",
      "name": "收纳好物旗舰店",
      "logo_url": "https://promotion.pddpic.com/example-logo.png",
      "location": null,
      "followers": 12000,
      "ratings": {
        "综合体验": 4.7
      },
      "tags": [
        "5年老店"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "pinduoduo.get.shop",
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

### How much does the Pinduoduo shop details API cost?

One call costs $0.012 and returns one shop. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Pinduoduo (拼多多) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Pinduoduo (拼多多); nothing is fetched with your own Pinduoduo (拼多多) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Pinduoduo (拼多多) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Pinduoduo (拼多多) endpoints

- [Pinduoduo Ten Billion Subsidy products](https://okdata.online/apis/pinduoduo/subsidy/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo subsidy check](https://okdata.online/apis/pinduoduo/subsidy/checks/list/): $0.012 per call · about 2 products per page
- [Pinduoduo flash sale products](https://okdata.online/apis/pinduoduo/flash_sales/products/list/): $0.06 per call · about 18 products per page
- [Pinduoduo channel sections](https://okdata.online/apis/pinduoduo/channels/list/): $0.007 per call · about 320 results per page
- [Pinduoduo channel section products](https://okdata.online/apis/pinduoduo/channels/products/list/): $0.06 per call · about 20 products per page
- [Pinduoduo live rooms](https://okdata.online/apis/pinduoduo/live/rooms/list/): $0.06 per call · about 16 results per page
- [Pinduoduo selection categories](https://okdata.online/apis/pinduoduo/categories/selection/list/): $0.007 per call · about 218 results per page
- [Pinduoduo product search](https://okdata.online/apis/pinduoduo/products/search/): $0.012 per call · about 20 products per page
- [Pinduoduo search suggestions](https://okdata.online/apis/pinduoduo/keywords/related/): $0.007 per call · about 20 results per page
- [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/): $0.007 per call · about 20 board entries per page
- [Pinduoduo category tree](https://okdata.online/apis/pinduoduo/categories/list/): $0.007 per call · about 588 results per page
- [Pinduoduo category products](https://okdata.online/apis/pinduoduo/categories/products/list/): $0.012 per call · about 20 products per page
- [Pinduoduo home feed](https://okdata.online/apis/pinduoduo/home/products/list/): $0.022 per call · about 20 products per page
- [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Pinduoduo shop products](https://okdata.online/apis/pinduoduo/shops/products/list/): $0.012 per call · about 20 products per page
