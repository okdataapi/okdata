# Amazon Today's Deals API

> The first 30 products on an Amazon store's Today's Deals page, in Amazon's order, for all departments or one, in one answer: the deal price and the crossed-out list price, the discount in percent and the badges Amazon shows (ext.discount_percent, ext.discount_label, ext.deal_label), brand, rating, number of ratings, whether it is in stock, and the photo. Where the page shows them, when the deal ends (ext.ends_at) and how much of a lightning deal is claimed (ext.claimed_percent).

Canonical page: https://okdata.online/apis/amazon/deals/list/

- **Endpoint**: `GET /v1/amazon/list/deals`
- **ID**: `amazon.list.deals`
- **Price**: $0.0025 per call · about 30 products per page
- **Returns**: a page of about 30 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0025 and returns one page of about 30 products. Collecting 1,000 products takes about 34 calls, $0.085 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `country` | string: US / GB / DE / NL / BE / PL / SE / IE / CA / MX / BR / AU / JP / IN / SG / AE / SA / TR | no | `US` | The Amazon store, by country: US (amazon.com, the default), GB (amazon.co.uk), DE, JP and 14 more. Prices come in that store's currency. |
| `category` | string | no |  | One department's deals, by its ID: on amazon.com 493964 is electronics, 1063498 home and kitchen, 3760931 health and household, 11055981 beauty and 165795011 toys. All departments when left out; an ID that is not a deals department gives an empty list. (e.g. `493964`) |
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
curl "https://api.okdata.online/v1/amazon/list/deals" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/amazon/list/deals",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/amazon/list/deals');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "amazon.list.deals"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Amazon Today's Deals and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "B0GTS6KPPB",
        "url": "https://www.amazon.com/dp/B0GTS6KPPB",
        "title": "Fanttik Cafein 11 Portable Espresso Maker, 20 Bar",
        "price": 109.99,
        "original_price": 159.99,
        "currency": "USD",
        "sold": null,
        "rating": 4.3,
        "reviews": 119,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": null,
          "name": "Fanttik",
          "url": null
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
    "capability": "amazon.list.deals",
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

### How much does the Amazon Today's Deals API cost?

One call costs $0.0025 and returns one page of about 30 products. Collecting 1,000 products takes about 34 calls, $0.085 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Amazon account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Amazon; nothing is fetched with your own Amazon account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Amazon does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Amazon endpoints

- [Amazon product search](https://okdata.online/apis/amazon/products/search/): $0.022 per call · about 48 products per page
- [Amazon product details](https://okdata.online/apis/amazon/products/get/): $0.022 per call
- [Amazon product reviews](https://okdata.online/apis/amazon/products/reviews/list/): $0.022 per call · about 10 reviews per page
- [Amazon Best Sellers](https://okdata.online/apis/amazon/bestsellers/list/): $0.022 per call · about 50 products per page
- [Amazon category products](https://okdata.online/apis/amazon/categories/products/list/): $0.035 per call · about 48 products per page
- [Amazon product offers](https://okdata.online/apis/amazon/products/offers/list/): $0.016 per call · about 10 results per page
- [Amazon seller products](https://okdata.online/apis/amazon/sellers/products/list/): $0.022 per call · about 16 products per page
- [Amazon product stock](https://okdata.online/apis/amazon/products/stock/get/): $0.016 per call
- [Amazon keyword search volume](https://okdata.online/apis/amazon/keywords/volume/list/): $0.028 per call · about 20 results per page
- [Amazon product ranked keywords](https://okdata.online/apis/amazon/products/keywords/list/): $0.60 per call · about 20 results per page
- [Amazon shared keywords of products](https://okdata.online/apis/amazon/keywords/intersections/list/): $0.028 per call · about 100 results per page
- [Amazon seller feedback](https://okdata.online/apis/amazon/sellers/reviews/list/): $0.0035 per call · about 5 reviews per page
- [Amazon creator storefront](https://okdata.online/apis/amazon/creators/storefront/get/): $0.005 per call
- [Amazon search suggestions](https://okdata.online/apis/amazon/suggestions/list/): $0.0025 per call · about 10 board entries per page
- [Amazon Best Sellers categories](https://okdata.online/apis/amazon/bestsellers/categories/list/): $0.0025 per call · about 40 results per page
- [Amazon product review summary](https://okdata.online/apis/amazon/products/review_summary/get/): $0.035 per call
- [Amazon seller profile](https://okdata.online/apis/amazon/sellers/get/): $0.0025 per call
