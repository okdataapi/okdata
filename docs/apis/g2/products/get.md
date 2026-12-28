# G2 software profile API

> One software product on G2: star rating (and out of ten), vendor, pricing plans, features and images.

Canonical page: https://okdata.online/apis/g2/products/get/

- **Endpoint**: `GET /v1/g2/products/get`
- **ID**: `g2.products.get`
- **Price**: $0.0035 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The product's G2 link, https://www.g2.com/products/<slug>. (e.g. `https://www.g2.com/products/creatio-ai-crm`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Product](https://okdata.online/docs/objects/product/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Product ID in the shop. |
| `url` | string | Product page. |
| `title` | string | Product title. |
| `price` | number \| null | Current price (the lowest variant), in the currency given. |
| `original_price` | number \| null | List price before discount, where shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `sold` | integer \| null | Units sold, as the shop shows it. |
| `rating` | number \| null | Average stars, 0 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `images` | string[] \| null | Product image URLs. |
| `shop` | ShopRef | Who sells it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/g2/products/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.g2.com/products/creatio-ai-crm'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/g2/products/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.g2.com/products/creatio-ai-crm"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/g2/products/get');
url.searchParams.set('url', "https://www.g2.com/products/creatio-ai-crm");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "g2.products.get",
    "url": "https://www.g2.com/products/creatio-ai-crm"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use G2 software profile and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "creatio-ai-crm",
      "url": "https://www.g2.com/products/creatio-ai-crm",
      "title": "Creatio AI CRM",
      "price": null,
      "original_price": null,
      "currency": null,
      "sold": null,
      "rating": 4.6,
      "reviews": 396,
      "images": [
        "https://cdn.example.com/product/1.jpg"
      ],
      "shop": {
        "id": "creatio",
        "name": "Creatio",
        "url": "https://www.g2.com/sellers/creatio"
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "g2.products.get",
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

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the G2 software profile API cost?

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a G2 account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from G2; nothing is fetched with your own G2 account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if G2 does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More G2 endpoints

- [G2 software search](https://okdata.online/apis/g2/products/search/): $0.0035 per call · about 10 products per page
- [G2 software reviews](https://okdata.online/apis/g2/products/reviews/list/): $0.0035 per call · about 20 reviews per page
- [G2 product comparison](https://okdata.online/apis/g2/products/comparison/list/): $0.0035 per call · about 3 results per page
- [G2 software alternatives](https://okdata.online/apis/g2/products/alternatives/list/): $0.0035 per call · about 10 products per page
