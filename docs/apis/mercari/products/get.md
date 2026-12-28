# Mercari US item details API

> One Mercari US item by its ID or link: title, link, all photos, price in US dollars, the price before the seller cut it (original_price) and the seller's ID, name and profile link; ext has the status (on_sale, trading or sold_out), the condition, the brand, the description, who pays shipping (Buyer or Seller), the US state it ships from, likes, when it was listed and last updated, and the seller's star rating (out of 5), number of ratings, items sold and items for sale now.

Canonical page: https://okdata.online/apis/mercari/products/get/

- **Endpoint**: `GET /v1/mercari/get/product`
- **ID**: `mercari.get.product`
- **Price**: $0.0025 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The item ID, which starts with m, as mercari.search.products gives it. Give id or url. (e.g. `m60251979894`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.mercari.com/us/item/m60251979894/`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/mercari/get/product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=m60251979894'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/mercari/get/product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "m60251979894"},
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
const url = new URL('https://api.okdata.online/v1/mercari/get/product');
url.searchParams.set('id', "m60251979894");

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
    "capability": "mercari.get.product",
    "id": "m60251979894"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Mercari US item details and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "m97620374777",
      "url": "https://www.mercari.com/us/item/m97620374777/",
      "title": "Ring Fit Adventure for Nintendo Switch (Very Good) - Ring & Game NO Leg STRAP",
      "price": 28,
      "original_price": 34,
      "currency": "USD",
      "sold": null,
      "rating": null,
      "reviews": null,
      "images": [
        "https://u-mercari-images.mercdn.net/photos/m97620374777_1.jpg?1797864709"
      ],
      "shop": {
        "id": "205752488",
        "name": "JrM Distribution",
        "url": "https://www.mercari.com/u/205752488/"
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "mercari.get.product",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Mercari US item details API cost?

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Mercari account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Mercari; nothing is fetched with your own Mercari account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Mercari does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Mercari endpoints

- [Mercari US item search](https://okdata.online/apis/mercari/products/search/): $0.028 per call · about 20 products per page
